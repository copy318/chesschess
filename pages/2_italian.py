import streamlit as st

st.title("이탈리안 게임의 바리에이션")

st.write("이탈리안 게임(Italian Game)은 1.e4 e5 2.Nf3 Nc6 3.Bc4로 시작하는 오프닝입니다. 검은색의 응수에 따라 다양한 바리에이션이 있습니다.")

st.header("1. 클래식 디펜스 (Classical Defense)")
st.write("흰색: e4 e5 Nf3 Nc6 Bc4")
st.write("검은색: Bc5")
st.write("설명: 검은색이 비숍을 c5로 이동시키는 가장 일반적인 응수입니다. Giuoco Piano나 Evans Gambit으로 이어질 수 있습니다.")

st.header("2. 헝가리안 디펜스 (Hungarian Defense)")
st.write("흰색: e4 e5 Nf3 Nc6 Bc4")
st.write("검은색: Be7")
st.write("설명: 검은색이 비숍을 e7로 이동시키는 덜 일반적인 응수입니다. 흰색의 공격을 피하려는 전략입니다.")

st.header("3. 투 나이츠 디펜스 (Two Knights Defense)")
st.write("흰색: e4 e5 Nf3 Nc6 Bc4")
st.write("검은색: Nf6")
st.write("흰색: Ng5")
st.write("설명: 검은색이 나이트를 f6로 이동시키고, 흰색이 Ng5로 공격합니다. Fried Liver Attack으로 이어질 수 있습니다.")

st.header("4. 프라이드 리버 어택 (Fried Liver Attack)")
st.write("흰색: e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Nxd5 Nxf7")
st.write("설명: Two Knights Defense에서 흰색이 폰을 희생하여 공격하는 변형입니다. 위험하지만 흥미로운 라인입니다.")

st.header("5. 주오코 피아노 (Giuoco Piano)")
st.write("흰색: e4 e5 Nf3 Nc6 Bc4 Bc5 c3")
st.write("설명: 흰색이 c3로 센터를 강화하는 조용한 변형입니다. 전략적인 게임을 유도합니다.")

st.header("6. 에반스 갬빗 (Evans Gambit)")
st.write("흰색: e4 e5 Nf3 Nc6 Bc4 Bc5 b4")
st.write("설명: 흰색이 b4로 폰을 희생하여 빠른 발전을 추구합니다. 공격적인 변형입니다.")

st.write("이 외에도 많은 변형이 있습니다. 각 변형은 다른 전략과 전술을 요구합니다.")