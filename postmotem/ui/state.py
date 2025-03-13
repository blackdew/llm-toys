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

def init_session_state():
    """세션 상태 변수 초기화"""
    if "transcription" not in st.session_state:
        st.session_state.transcription = None
    if "api_key_input" not in st.session_state:
        st.session_state.api_key_input = API_KEY or ""
    if "is_processing" not in st.session_state:
        st.session_state.is_processing = False

def update_api_key(new_api_key):
    """API 키 업데이트"""
    if new_api_key != st.session_state.api_key_input:
        st.session_state.api_key_input = new_api_key
        os.environ["OPENAI_API_KEY"] = new_api_key
        return True
    return False

def set_processing_state(is_processing):
    """처리 상태 설정"""
    st.session_state.is_processing = is_processing

def update_transcription(transcription):
    """변환된 텍스트 업데이트"""
    st.session_state.transcription = transcription 