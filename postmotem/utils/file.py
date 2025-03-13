import os
import tempfile
import streamlit as st

def save_uploaded_file(uploaded_file):
    """업로드된 파일을 임시 파일로 저장하고 경로 반환"""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            return tmp_file.name
    except Exception as e:
        st.error(f"파일 저장 중 오류가 발생했습니다: {str(e)}")
        return None

def cleanup_temp_file(file_path):
    """임시 파일 삭제"""
    try:
        if file_path and os.path.exists(file_path):
            os.unlink(file_path)
            return True
    except Exception as e:
        st.error(f"파일 삭제 중 오류가 발생했습니다: {str(e)}")
        return False 