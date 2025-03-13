import openai
import streamlit as st
import os
import sys

# Add parent directory to path for imports to work consistently
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Now imports will work regardless of how the app is run
from postmotem.config import API_KEY

def transcribe_audio(audio_file_path):
    """오디오 파일을 Whisper API를 사용하여 텍스트로 변환"""
    if not API_KEY:
        st.error("OpenAI API 키가 환경변수에 설정되어 있지 않습니다. direnv 설정 또는 환경변수를 확인해주세요.")
        return None
    
    try:
        client = openai.OpenAI(api_key=API_KEY)
        with open(audio_file_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file
            )
        return transcript.text
    except Exception as e:
        st.error(f"음성 변환 중 오류가 발생했습니다: {str(e)}")
        return None 