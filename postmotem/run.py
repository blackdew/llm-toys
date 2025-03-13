#!/usr/bin/env python3
"""
Postmortem 실행 스크립트
이 스크립트는 Streamlit을 사용하여 Postmortem 앱을 실행합니다.
"""

import streamlit.web.cli as stcli
import sys
import os

def main():
    """Streamlit 앱 실행 함수"""
    # 현재 디렉토리의 app.py 경로 설정
    dir_path = os.path.dirname(os.path.realpath(__file__))
    app_path = os.path.join(dir_path, "app.py")
    
    # 패키지 루트 디렉토리를 Python 경로에 추가
    root_dir = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
    if root_dir not in sys.path:
        sys.path.insert(0, root_dir)
    
    # Streamlit 실행
    sys.argv = ["streamlit", "run", app_path, "--browser.serverAddress=localhost", "--server.port=8501"]
    sys.exit(stcli.main())

if __name__ == "__main__":
    main() 