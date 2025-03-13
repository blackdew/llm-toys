import streamlit as st
import os
import sys

# Add parent directory to path for imports to work consistently
# when running directly or as a module
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Now imports will work regardless of how the app is run
from postmotem.ui.state import init_session_state
from postmotem.ui.components import (
    render_header, 
    render_sidebar, 
    render_file_uploader,
    render_file_info,
    render_transcription_section
)

def main():
    """메인 앱 실행 함수"""
    # 세션 상태 초기화
    init_session_state()
    
    # UI 렌더링
    render_header()
    render_sidebar()
    
    # 파일 업로드 처리
    uploaded_file = render_file_uploader()
    
    if uploaded_file is not None:
        render_file_info(uploaded_file)
        render_transcription_section(uploaded_file)
    
    # 앱 상태 메시지
    st.success("🎉 Postmortem 앱이 성공적으로 실행되었습니다!")

# 앱 실행
if __name__ == "__main__":
    main() 