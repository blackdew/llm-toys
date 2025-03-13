import os
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()

# API 설정
API_KEY = os.getenv("OPENAI_API_KEY")

# 지원되는 오디오 형식
SUPPORTED_AUDIO_FORMATS = ["mp3", "wav", "m4a", "ogg"]

# 앱 정보
APP_NAME = "Postmortem - 음성 회고 도구"
APP_DESCRIPTION = """
    ### 👋 안녕하세요!
    이 앱은 녹음된 음성 파일을 텍스트로 변환하여 회고를 도와주는 도구입니다.
    OpenAI Whisper API를 사용하여 음성을 텍스트로 변환합니다.
"""
APP_INFO = "Postmortem은 음성 파일을 텍스트로 변환하여 회고를 도와주는 앱입니다."
COPYRIGHT = "© 2023 Postmortem" 