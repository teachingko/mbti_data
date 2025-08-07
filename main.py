import streamlit as st
import pandas as pd
import altair as alt

# CSV 파일 업로드
st.title("세계 MBTI 유형 평균 분포 시각화")
uploaded_file = st.file_uploader("MBTI 국가별 데이터 CSV 파일을 업로드하세요.", type="csv")

if uploaded_file is not None:
    # CSV 읽기
    df = pd.read_csv(uploaded_file)

    # MBTI 유형 열만 추출 (Country 제외)
    mbti_types = df.columns[1:]
    
    # 평균 계산
    avg_mbti = df[mbti_types].mean().sort_values(ascending=False).reset_index()
    avg_mbti.columns = ['MBTI', 'Average']

    # 퍼센트로 변환
    avg_mbti['Average (%)'] = avg_mbti['Average'] * 100

    # 표 출력
    st.subheader("MBTI 유형별 세계 평균 (%)")
    st.dataframe(avg_mbti[['MBTI', 'Average (%)']])

    # Altair 바 차트
    chart = alt.Chart(avg_mbti).mark_bar().encode(
        x=alt.X('MBTI', sort='-y'),
        y=alt.Y('Average (%)'),
        tooltip=['MBTI', 'Average (%)']
    ).properties(
        width=700,
        height=400,
        title="세계 MBTI 평균 분포"
    )

    st.altair_chart(chart, use_container_width=True)
