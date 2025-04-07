import os
import tempfile
import streamlit as st

def save_uploaded_file(uploaded_file):
    """업로드된 파일을 임시 파일로 저장하고 경로 반환"""
    try:
        # 디버깅 정보 표시
        st.info(f"업로드된 파일: {uploaded_file.name}, 타입: {uploaded_file.type}, 크기: {uploaded_file.size / 1024:.2f} KB")
        
        # 파일 확장자 확인
        file_extension = uploaded_file.name.split('.')[-1].lower()
        st.info(f"파일 확장자: {file_extension}")
        
        # 임시 파일 생성 및 저장
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file_extension}") as tmp_file:
            tmp_file_path = tmp_file.name
            tmp_file.write(uploaded_file.getvalue())
            
            # 파일이 제대로 저장되었는지 확인
            st.info(f"임시 파일 저장 완료: {tmp_file_path}")
            st.info(f"임시 파일 크기: {os.path.getsize(tmp_file_path) / 1024:.2f} KB")
            
            return tmp_file_path
    except Exception as e:
        st.error(f"파일 저장 중 오류가 발생했습니다: {str(e)}")
        st.exception(e)  # 자세한 예외 정보 표시
        return None

def cleanup_temp_file(file_path):
    """임시 파일 삭제"""
    try:
        if file_path and os.path.exists(file_path):
            st.info(f"임시 파일 삭제: {file_path}")
            os.unlink(file_path)
            return True
        else:
            st.warning(f"삭제할 파일이.존재하지 않습니다: {file_path}")
            return False
    except Exception as e:
        st.error(f"파일 삭제 중 오류가 발생했습니다: {str(e)}")
        st.exception(e)  # 자세한 예외 정보 표시
        return False 