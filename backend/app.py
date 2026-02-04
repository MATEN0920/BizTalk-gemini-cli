import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import groq

# .env 파일에서 환경 변수를 로드합니다.
load_dotenv()

app = Flask(__name__)
# CORS를 설정하여 모든 도메인에서의 요청을 허용합니다.
# 실제 프로덕션 환경에서는 특정 도메인만 허용하도록 수정해야 합니다.
CORS(app)

# Groq API 클라이언트 초기화 (Sprint 1에서는 초기 설정만 진행)
# API 키가 .env 파일에 설정되어 있는지 확인합니다.
try:
    groq_api_key = os.environ.get("GROQ_API_KEY")
    if not groq_api_key or groq_api_key == "YOUR_GROQ_API_KEY_HERE":
        print("Warning: GROQ_API_KEY is not set in .env file. API calls will fail.")
        client = None
    else:
        client = groq.Groq(api_key=groq_api_key)
except Exception as e:
    print(f"Error initializing Groq client: {e}")
    client = None

@app.route('/health', methods=['GET'])
def health_check():
    """헬스 체크 엔드포인트"""
    return jsonify({"status": "ok"}), 200

@app.route('/api/convert', methods=['POST'])
def convert_tone():
    """
    사용자의 텍스트를 비즈니스 말투로 변환하는 API 엔드포인트입니다.
    Sprint 1에서는 실제 AI 연동 대신 더미(dummy) 데이터를 반환합니다.
    """
    data = request.get_json()
    if not data or 'text' not in data or 'target' not in data:
        return jsonify({"error": "Invalid request. 'text' and 'target' are required."}), 400

    original_text = data.get('text')
    target = data.get('target')

    # Sprint 1 목표: 더미 응답 반환
    # 향후 Sprint에서 실제 Groq API 호출 로직으로 대체될 부분입니다.
    
    # 예시: 실제 API 호출 로직 (주석 처리)
    # if client:
    #     try:
    #         # 대상별 프롬프트 엔지니어링 (추후 구체화)
    #         prompts = {
    #             "상사": "다음 문장을 상사에게 보고하는 형식의 정중한 어투로 바꿔주세요:",
    #             "타팀 동료": "다음 문장을 동료에게 협업을 요청하는 정중하고 부드러운 어투로 바꿔주세요:",
    #             "고객": "다음 문장을 고객에게 안내하는 공식적이고 신뢰감 있는 어투로 바꿔주세요:"
    #         }
    #         system_prompt = prompts.get(target, "다음 문장을 비즈니스 상황에 맞게 공손한 어투로 바꿔주세요:")
            
    #         chat_completion = client.chat.completions.create(
    #             messages=[
    #                 {"role": "system", "content": system_prompt},
    #                 {"role": "user", "content": original_text},
    #             ],
    #             model="llama3-8b-8192",
    #         )
    #         converted_text = chat_completion.choices[0].message.content
    #     except Exception as e:
    #         return jsonify({"error": f"An error occurred with the AI service: {e}"}), 500
    # else:
    #     return jsonify({"error": "AI service is not configured."}), 500

    # Sprint 1 더미 응답
    dummy_responses = {
        "상사": f"[상사에게 보고하는 어투로 변환됨] 원문: {original_text}",
        "타팀 동료": f"[동료에게 협업을 요청하는 어투로 변환됨] 원문: {original_text}",
        "고객": f"[고객에게 안내하는 어투로 변환됨] 원문: {original_text}"
    }
    converted_text = dummy_responses.get(target, f"[알 수 없는 대상] 원문: {original_text}")

    return jsonify({
        "original_text": original_text,
        "converted_text": converted_text,
        "target": target
    })

if __name__ == '__main__':
    # 디버그 모드로 Flask 앱을 실행합니다.
    # 실제 프로덕션에서는 Gunicorn과 같은 WSGI 서버를 사용해야 합니다.
    app.run(debug=True, port=5000)
