import streamlit as st
import math

st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 화면을 두 단으로 나누기
col1, col2 = st.columns(2)

with col1:
    # 입력 영역
    total_amount = st.number_input("총 금액(원)", min_value=0, value=100000, step=1000)
    num_people = st.number_input("인원 수(명)", min_value=1, value=4, step=1)
    tip_percentage = st.slider("팁/서비스 비율(%)", min_value=0, max_value=100, value=10)

    # 버튼 영역
    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        clear_btn = st.button("Clear")
    with btn_col2:
        submit_btn = st.button("Submit")

with col2:
    # 결과 출력 영역
    if submit_btn:
        # 계산 로직
        tip_amount = total_amount * (tip_percentage / 100)
        final_total = total_amount + tip_amount
        per_person = final_total / num_people

        # 소수점 올림 처리
        final_total = math.ceil(final_total)
        per_person = math.ceil(per_person)

        st.write("1인당 금액(원)")
        st.subheader(f"{per_person}")

        st.write("팁 포함 총 금액(원)")
        st.subheader(f"{final_total}")

    elif clear_btn:
        # Clear 버튼 클릭 시 화면 초기화
        st.rerun()