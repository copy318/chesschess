import streamlit as st

st.set_page_config(
    page_title="Chess App",
    page_icon="♟️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🎈 Chess App")
st.write(
    "체스 오프닝과 전략을 배우는 앱입니다. 사이드바에서 페이지를 선택하세요."
)