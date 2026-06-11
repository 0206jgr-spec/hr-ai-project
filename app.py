import streamlit as st
import pandas as pd
import joblib

# 똑똑해진 8개 변수용 AI 불러오기
model = joblib.load('model.pkl')

st.title("핵심 인재 퇴사 예측 시스템 🏢")

# 1. 입력창 늘리기 (총 8개)
age = st.slider("나이", 18, 60, 30)
income = st.slider("월 급여", 1000, 20000, 5000)
overtime = st.selectbox("야근 여부", ["No", "Yes"])
job_sat = st.slider("직무 만족도", 1, 4, 3)
wlb = st.slider("워라밸", 1, 4, 3)
dept = st.selectbox("부서", ["Sales", "Research & Development", "Human Resources"])
years_comp = st.number_input("근속 연수", 0, 40, 5)
total_years = st.number_input("총 경력 기간", 0, 40, 10)

if st.button("예측하기"):
    # 2. 데이터 포장 (중요: 학습할 때 썼던 순서와 이름이 딱 맞아야 함!)
    input_df = pd.DataFrame({
        'Age': [age], 'MonthlyIncome': [income], 'OverTime': [1 if overtime=="Yes" else 0],
        'JobSatisfaction': [job_sat], 'WorkLifeBalance': [wlb],
        'YearsAtCompany': [years_comp], 'TotalWorkingYears': [total_years],
        'Department_Human Resources': [1 if dept=="Human Resources" else 0],
        'Department_Research & Development': [1 if dept=="Research & Development" else 0],
        'Department_Sales': [1 if dept=="Sales" else 0]
    })
    
    # 3. AI 예측 결과
    prob = model.predict_proba(input_df)[0][1] * 100
    if prob > 50:
        st.error(f"⚠️ 퇴사 위험이 높습니다! ({prob:.1f}%)")
    else:
        st.success(f"✅ 안전합니다! ({prob:.1f}%)")