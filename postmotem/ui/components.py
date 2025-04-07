import streamlit as st
import os
import sys

# Add parent directory to path for imports to work consistently
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Now imports will work regardless of how the app is run
from postmotem.config import SUPPORTED_AUDIO_FORMATS, APP_NAME, APP_DESCRIPTION, APP_INFO, COPYRIGHT, API_KEY
from postmotem.utils.file import save_uploaded_file, cleanup_temp_file
from postmotem.utils.audio import transcribe_audio
from postmotem.ui.state import set_processing_state, update_transcription

def render_header():
    """앱 헤더 렌더링"""
    st.title(APP_NAME)
    st.markdown(APP_DESCRIPTION)

def render_sidebar():
    """사이드바 렌더링"""
    with st.sidebar:
        st.header("앱 정보")
        st.info(APP_INFO)
        
        # API 상태 표시
        st.header("API 상태")
        if API_KEY:
            st.success("✅ OpenAI API 키가 환경변수에서 로드되었습니다.")
        else:
            st.error("❌ OpenAI API 키가 설정되지 않았습니다. .env 파일 또는 환경변수를 확인해주세요.")
        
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
        if not API_KEY:
            st.error("OpenAI API 키가 환경변수에 설정되어 있지 않습니다. direnv 설정 또는 환경변수를 확인해주세요.")
            return
        
        with st.spinner("음성을 텍스트로 변환 중..."):
            set_processing_state(True)
            
            # 디버그 정보 표시 섹션
            with st.expander("디버그 정보", expanded=False):
                st.info("음성 변환 디버그 정보가 여기에 표시됩니다.")
                debug_container = st.container()
            
            # 파일 저장
            temp_file_path = save_uploaded_file(uploaded_file)
            if temp_file_path:
                try:
                    # 음성 변환 (언어 선택 옵션 추가)
                    language = "ko"  # 기본값은 한국어
                    
                    # 사용자 언어 선택 옵션
                    lang_options = {"한국어": "ko", "영어": "en", "일본어": "ja", "중국어": "zh", "자동 감지": None}
                    selected_lang = st.radio("오디오 언어 선택:", list(lang_options.keys()), index=0)
                    language = lang_options[selected_lang]
                    
                    # 음성 변환 실행
                    with debug_container:
                        transcription = transcribe_audio(
                            temp_file_path, 
                            retries=3, 
                            language=language
                        )
                    
                    # 임시 파일 삭제
                    cleanup_temp_file(temp_file_path)
                    
                    if transcription:
                        update_transcription(transcription)
                        st.success("음성 변환이 완료되었습니다!")
                    else:
                        st.error("음성 변환에 실패했습니다. 디버그 정보를 확인해주세요.")
                except Exception as e:
                    st.error(f"처리 중 오류가 발생했습니다: {str(e)}")
                    st.exception(e)
                    
                    # 임시 파일 삭제 시도
                    cleanup_temp_file(temp_file_path)
            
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
            try:
                # 현재 시간을 이용한 파일명 생성
                import datetime
                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"transcription_{timestamp}.txt"
                
                # 텍스트 파일로 저장
                with open(filename, "w", encoding="utf-8") as f:
                    f.write(st.session_state.transcription)
                
                st.success(f"텍스트가 '{filename}' 파일로 저장되었습니다.")
                
                # 다운로드 버튼 제공
                with open(filename, "r", encoding="utf-8") as f:
                    st.download_button(
                        label="텍스트 파일 다운로드",
                        data=f.read(),
                        file_name=filename,
                        mime="text/plain"
                    )
            except Exception as e:
                st.error(f"파일 저장 중 오류가 발생했습니다: {str(e)}")
                st.exception(e) 