import streamlit as st

# 앱 제목 설정
st.title("Postmortem - 음성 회고 도구")

# 간단한 소개
st.markdown("""
    ### 👋 안녕하세요!
    이 앱은 녹음된 음성 파일을 텍스트로 변환하여 회고를 도와주는 도구입니다.
    OpenAI Whisper API를 사용하여 음성을 텍스트로 변환합니다.
""")

# Hello World 메시지
st.success("🎉 Postmortem 앱이 성공적으로 실행되었습니다!")

# 사이드바에 앱 정보 표시
with st.sidebar:
    st.header("앱 정보")
    st.info("Postmortem은 음성 파일을 텍스트로 변환하여 회고를 도와주는 앱입니다.")
    st.write("© 2023 Postmortem") 