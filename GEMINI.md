# GEMINI.md: BizTone Converter (업무 말투 변환기)

## 프로젝트 개요

BizTone Converter는 직장인, 특히 신입사원들이 일상적인 언어를 상사, 동료, 고객 등 다양한 대상에 적합한 비즈니스 지향적인 어조로 변환하도록 돕기 위해 설계된 AI 기반 웹 솔루션입니다. 이 솔루션은 커뮤니케이션 효율성을 개선하고, 커뮤니케이션 품질을 표준화하며, 조직 내 교육 비용을 절감하는 것을 목표로 합니다. 이 솔루션은 텍스트 변환을 위한 Groq AI API와 통합된 Python Flask 백엔드, 그리고 HTML, Tailwind CSS, JavaScript로 구축된 정적 프런트엔드로 구성됩니다.

## 빌드 및 실행

프로젝트를 로컬에서 빌드하고 실행하려면 다음 단계를 따르세요.

1.  **리포지토리 클론:**
    ```bash
    git clone <repository_url>
    cd biztalk_llm
    ```

2.  **Python 백엔드 설정:**
    *   **가상 환경 생성:**
        ```bash
        python -m venv .venv
        ```
    *   **가상 환경 활성화:**
        *   Windows:
            ```bash
            .venv\Scripts\activate
            ```
        *   macOS/Linux:
            ```bash
            source .venv/bin/activate
            ```
    *   **의존성 설치:**
        ```bash
        pip install -r backend/requirements.txt
        ```
    *   **`.env` 파일 생성:** 프로젝트 루트 디렉토리에 `.env` 파일을 생성하고 Groq AI API 키를 추가하세요:
        ```
        GROQ_API_KEY=your_groq_api_key_here
        ```
        (여기서 `your_groq_api_key_here`를 실제 Groq API 키로 대체하세요.)
    *   **Flask 백엔드 실행:**
        ```bash
        python backend/app.py
        ```
        백엔드는 기본적으로 `http://127.0.0.1:5000`에서 실행됩니다.

3.  **프런트엔드 접속:**
    *   Flask 백엔드가 `frontend/index.html` 파일을 제공합니다.
    *   웹 브라우저를 열고 `http://127.0.0.1:5000`으로 이동하세요.

## 개발 컨벤션

*   **프로젝트 구조:** 프로젝트는 `backend/` (Flask 애플리케이션) 및 `frontend/` (정적 웹 파일)로 모듈화되어 있습니다.
*   **환경 변수:** Groq AI API 키와 같은 민감한 정보는 프로젝트 루트에 있는 `.env` 파일에 저장하고 `python-dotenv`를 사용하여 로드해야 합니다.
*   **CORS:** `Flask-CORS`를 사용하여 Flask 백엔드에 대해 Cross-Origin Resource Sharing이 활성화되어 프런트엔드からの 요청을 허용합니다.
*   **프런트엔드 스타일링:** 개발을 위해 CDN을 통해 통합된 Tailwind CSS가 프런트엔드 스타일링에 사용됩니다.
*   **버전 관리:** Git이 버전 관리에 사용되며, `.gitignore`는 일반적인 개발 아티팩트(`__pycache__`, `.venv`, `.env*` 등)를 무시하도록 구성되어 있습니다.
*   **API 통신:** 프런트엔드는 비동기 `fetch` 요청을 사용하여 백엔드와 통신합니다.
*   **AI 모델:** 텍스트 변환을 위해 Groq AI API를 통해 `moonshotai/kimi-k2-instruct-0905` 모델이 사용됩니다.