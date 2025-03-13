import streamlit as st
import os
import sys

# Add parent directory to path for imports to work consistently
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Now imports will work regardless of how the app is run
from postmotem.config import SUPPORTED_AUDIO_FORMATS, APP_NAME, APP_DESCRIPTION, APP_INFO, COPYRIGHT
from postmotem.utils.file import save_uploaded_file, cleanup_temp_file
from postmotem.utils.audio import transcribe_audio
from postmotem.ui.state import update_api_key, set_processing_state, update_transcription

def render_header():
    """앱 헤더 렌더링"""
    st.title(APP_NAME)
    st.markdown(APP_DESCRIPTION)

def render_sidebar():
    """사이드바 렌더링"""
    with st.sidebar:
        st.header("앱 정보")
        st.info(APP_INFO)
        
        # API 키 설정
        st.header("API 설정")
        api_key = st.text_input(
            "OpenAI API 키",
            value=st.session_state.api_key_input,
            type="password",
            help="OpenAI API 키를 입력하세요. 입력한 키는 이 세션에서만 사용됩니다."
        )
        
        update_api_key(api_key)
        
        st.write(COPYRIGHT)

def render_file_uploader():
    """파일 업로드 UI 렌더링"""
    st.header("음성 파일 업로드")
    st.write("변환하려는 음성 파일을 업로드해주세요.")
    
    uploaded_file = st.file_uploader(
        "음성 파일 선택", 
        type=SUPPORTED_AUDIO_FORMATS, 
        help=f"지원 형식: {', '.join(format.upper() for format in SUPPORTED_AUDIO_FORMATS)}"
    )
    
    return uploaded_file

def render_file_info(uploaded_file):
    """업로드된 파일 정보 표시"""
    file_details = {
        "파일명": uploaded_file.name,
        "파일 유형": uploaded_file.type,
        "파일 크기": f"{uploaded_file.size / 1024:.2f} KB"
    }
    
    st.write("### 업로드된 파일 정보")
    for key, value in file_details.items():
        st.write(f"**{key}:** {value}")
    
    # 오디오 재생 기능 제공
    st.audio(uploaded_file, format=uploaded_file.type)

def render_transcription_section(uploaded_file):
    """텍스트 변환 섹션 렌더링"""
    if st.button("텍스트 변환 시작", disabled=st.session_state.is_processing):
        if not st.session_state.api_key_input:
            st.error("OpenAI API 키가 필요합니다. 사이드바에서 API 키를 설정해주세요.")
            return
        
        with st.spinner("음성을 텍스트로 변환 중..."):
            set_processing_state(True)
            # 파일 저장
            temp_file_path = save_uploaded_file(uploaded_file)
            if temp_file_path:
                # 음성 변환
                transcription = transcribe_audio(temp_file_path)
                # 임시 파일 삭제
                cleanup_temp_file(temp_file_path)
                
                if transcription:
                    update_transcription(transcription)
                    st.success("음성 변환이 완료되었습니다!")
            set_processing_state(False)
    
    # 변환된 텍스트 표시 및 편집
    if st.session_state.transcription:
        st.header("변환된 텍스트")
        edited_text = st.text_area(
            "텍스트 편집",
            value=st.session_state.transcription,
            height=300
        )
        
        if edited_text != st.session_state.transcription:
            update_transcription(edited_text)
            st.info("텍스트가 업데이트되었습니다.")
        
        if st.button("텍스트 저장"):
            # 텍스트 파일로 저장하는 기능 (향후 구현)
            st.info("텍스트 저장 기능은 곧 추가될 예정입니다.") 