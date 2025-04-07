import openai
import streamlit as st
import os
import sys
import tempfile
import time

# Add parent directory to path for imports to work consistently
current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

# Now imports will work regardless of how the app is run
from postmotem.config import API_KEY

def transcribe_audio(audio_file_path, retries=3, language="ko"):
    """
    오디오 파일을 Whisper API를 사용하여 텍스트로 변환
    
    Parameters:
    - audio_file_path: 오디오 파일 경로
    - retries: API 호출 실패 시 재시도 횟수
    - language: 오디오 언어 (기본값: 한국어)
    """
    if not API_KEY:
        st.error("OpenAI API 키가 환경변수에 설정되어 있지 않습니다. direnv 설정 또는 환경변수를 확인해주세요.")
        return None
    
    # 환경변수 상태 확인
    env_api_key = os.environ.get("OPENAI_API_KEY")
    st.info(f"환경변수 API 키 상태: {'설정됨' if env_api_key else '설정되지 않음'}")
    
    # config.py에서 가져온 API 키 상태 확인
    st.info(f"설정 파일 API 키 상태: {'설정됨' if API_KEY else '설정되지 않음'}")
    
    # 실제 사용할 API 키 결정
    using_api_key = API_KEY or env_api_key
    if not using_api_key:
        st.error("유효한 API 키를 찾을 수 없습니다.")
        return None
    
    # 파일 상태 확인
    try:
        if not os.path.exists(audio_file_path):
            st.error(f"파일이 존재하지 않습니다: {audio_file_path}")
            return None
        
        file_size_mb = os.path.getsize(audio_file_path) / (1024 * 1024)
        st.info(f"파일 경로: {audio_file_path}")
        st.info(f"파일 크기: {file_size_mb:.2f} MB")
        
        if file_size_mb > 25:
            st.error("파일 크기가 25MB를 초과합니다. Whisper API는 25MB 이하의 파일만 처리할 수 있습니다.")
            return None
        
        # API 호출 시도
        for attempt in range(retries):
            try:
                st.info(f"API 호출 시도 #{attempt+1}")
                
                # OpenAI 클라이언트 생성
                client = openai.OpenAI(api_key=using_api_key)
                
                # 파일 열기 및 API 호출
                with open(audio_file_path, "rb") as audio_file:
                    st.info("Whisper API 호출 중...")
                    transcript = client.audio.transcriptions.create(
                        model="whisper-1",
                        file=audio_file,
                        response_format="text",
                        language=language,
                        temperature=0.0  # 명확한 결과를 위해 낮은 temperature 사용
                    )
                    st.info("Whisper API 호출 완료")
                
                # 응답 처리
                if hasattr(transcript, 'text'):
                    return transcript.text
                else:
                    return transcript  # 최신 버전에서는 직접 텍스트를 반환할 수 있음
                    
            except openai.APIError as e:
                st.warning(f"API 오류 발생 (시도 #{attempt+1}/{retries}): {str(e)}")
                if attempt < retries - 1:
                    st.info(f"{2 ** attempt}초 후 재시도합니다...")
                    time.sleep(2 ** attempt)  # 지수 백오프
                else:
                    st.error("최대 재시도 횟수를 초과했습니다.")
                    st.exception(e)
                    return None
                    
            except Exception as e:
                st.error(f"예상치 못한 오류 발생: {str(e)}")
                st.exception(e)
                return None
                
    except Exception as e:
        st.error(f"음성 변환 준비 중 오류가 발생했습니다: {str(e)}")
        st.exception(e)
        return None 