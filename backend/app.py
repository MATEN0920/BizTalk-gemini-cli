import os
import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv

# .env 파일에서 환경 변수 로드
load_dotenv()

app = Flask(__name__, static_folder='../frontend', static_url_path='/')
# 프론트엔드からの 모든 출처에서의 요청을 허용
CORS(app) 

# Groq 클라이언트 초기화
# API 키는 환경 변수 'GROQ_API_KEY'에서 자동으로 로드됩니다.
try:
    groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    print("Groq client initialized successfully.")
except Exception as e:
    groq_client = None
    print(f"Error initializing Groq client: {e}")

@app.route('/api/convert', methods=['POST'])
def convert_text():
    """
    텍스트 변환을 위한 API 엔드포인트.
    Sprint 1에서는 실제 변환 로직 대신 더미 데이터를 반환합니다.
    """
    data = request.json
    original_text = data.get('text')
    target = data.get('target')

    if not original_text or not target:
        return jsonify({"error": "텍스트와 변환 대상은 필수입니다."}), 400

    # 대상별 프롬프트 정의
    prompts = {
        "상사": "다음 문장을 상사에게 보고하는 정중하고 격식 있는 비즈니스 말투로 변환해 주세요. 결론부터 명확하게 제시하고 신뢰성을 강조해 주세요.",
        "타팀 동료": "다음 문장을 타팀 동료에게 협업을 요청하는 친절하고 상호 존중하는 비즈니스 말투로 변환해 주세요. 요청 사항과 마감 기한을 명확히 전달해 주세요.",
        "고객": "다음 문장을 고객에게 전문성과 서비스 마인드를 강조하는 극존칭의 비즈니스 말투로 변환해 주세요. 안내, 공지, 사과 등의 목적에 부합하게 작성해 주세요."
    }

    system_prompt = prompts.get(target)

    if not system_prompt:
        return jsonify({"error": "유효하지 않은 변환 대상입니다."}), 400

    if groq_client is None:
        return jsonify({"error": "Groq API 클라이언트가 초기화되지 않았습니다. API 키를 확인해주세요."}), 500

    try:
        chat_completion = groq_client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": original_text,
                }
            ],
            model="moonshotai/kimi-k2-instruct-0905",
            temperature=0.7, # 텍스트 생성의 다양성 조절
            max_tokens=500, # 생성될 텍스트의 최대 길이
        )
        converted_text = chat_completion.choices[0].message.content
    except Exception as e:
        print(f"Groq API 호출 오류: {e}")
        return jsonify({"error": "텍스트 변환 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요."}), 500
    
    response_data = {
        "original_text": original_text,
        "converted_text": converted_text,
        "target": target
    }
    
    return jsonify(response_data)

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
