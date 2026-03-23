import streamlit as st

st.set_page_config(
    page_title="Chess App",
    page_icon="♟️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🎈 Chess App")

page = st.sidebar.selectbox("페이지 선택", ["홈", "기본 오프닝", "이탈리안 게임 변형"])

if page == "홈":
    st.subheader("환영합니다")
    st.write("체스 오프닝 학습 웹앱입니다. 사이드바에서 보고 싶은 페이지를 선택하세요.")

elif page == "기본 오프닝":
    st.header("체스의 기본 오프닝")
    st.write("체스의 오프닝은 게임의 시작 부분을 말하며, 기본적인 오프닝 몇 가지를 소개합니다.")

    st.subheader("1. 이탈리안 게임 (Italian Game)")
    st.write("1.e4 e5 2.Nf3 Nc6 3.Bc4: f7 공격을 노립니다.")

    st.subheader("2. 시칠리안 디펜스 (Sicilian Defense)")
    st.write("1.e4 c5: 비대칭형으로 복잡한 미들게임을 만듭니다.")

    st.subheader("3. 프렌치 디펜스 (French Defense)")
    st.write("1.e4 e6: 흑의 견고한 구조로 중앙을 차단합니다.")

    st.subheader("4. 퀸즈 갬빗 (Queen's Gambit)")
    st.write("1.d4 d5 2.c4: 흰이 센터를 압박하며 전략적 싸움을 시작합니다.")

elif page == "이탈리안 게임 변형":
    st.header("이탈리안 게임의 바리에이션")
    st.write("이탈리안 게임(1.e4 e5 2.Nf3 Nc6 3.Bc4)의 대표적인 변형입니다.")

    st.subheader("클래식 디펜스")
    st.write("...3...Bc5: 가장 전통적인 응수로 전략형 게임이 됩니다.")

    st.subheader("헝가리안 디펜스")
    st.write("...3...Be7: 안전한 선택, 급격한 전개를 피합니다.")

    st.subheader("투 나이츠 디펜스")
    st.write("...3...Nf6 4.Ng5: 공격적이고 복잡한 전개입니다.")

    st.subheader("프라이드 리버 어택")
    st.write("2...Nf6 4.Ng5 d5 5.exd5 Nxd5 6.Nxf7: 한때 실전 센세이션이었습니다.")
