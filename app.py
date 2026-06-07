import streamlit as st
import pandas as pd
import joblib

# 1. 저장된 AI 모델(심장) 불러오기
model = joblib.load('model.pkl')

# 2. 웹페이지 제목과 설명 꾸미기
st.title("핵심 인재 퇴사 예측 시스템 🏢")
st.write("직원들의 정보를 입력하면, AI가 퇴사 위험도를 예측해 줍니다.")

# 3. 사용자에게 데이터 입력받기 (슬라이더 및 선택창)
age = st.slider("나이 (Age)", 18, 60, 30)
monthly_income = st.slider("월 급여 (Monthly Income - 달러기준)", 1000, 20000, 5000)
overtime = st.selectbox("야근 여부 (OverTime)", ["아니오(No)", "예(Yes)"])
job_satisfaction = st.slider("직무 만족도 (1: 매우 낮음 ~ 4: 매우 높음)", 1, 4, 3)
work_life_balance = st.slider("워라밸 (1: 매우 나쁨 ~ 4: 매우 좋음)", 1, 4, 3)

# 4. 버튼을 누르면 AI가 예측 시작!
if st.button("퇴사 위험도 예측하기"):
    
    # 사용자가 입력한 글자를 AI가 아는 숫자로 바꾸기 (새로운 입력값에 대한 아주 간단한 전처리)
    overtime_num = 1 if overtime == "예(Yes)" else 0
    
    # AI에게 전달할 데이터 포장하기
    input_data = pd.DataFrame([[age, monthly_income, overtime_num, job_satisfaction, work_life_balance]],
                              columns=['Age', 'MonthlyIncome', 'OverTime', 'JobSatisfaction', 'WorkLifeBalance'])
    
    # AI의 예측 계산
    prediction = model.predict(input_data)
    probability = model.predict_proba(input_data)[0][1] * 100 # 퇴사할 확률(%)
    
    # 결과 화면에 띄우기
    st.markdown("---")
    if prediction[0] == 1:
        st.error(f"⚠️ **주의!** 이 직원은 가까운 시일 내에 퇴사할 위험이 높습니다. (퇴사 예측 확률: {probability:.1f}%)")
    else:
        st.success(f"✅ **안전!** 이 직원은 회사에 계속 다닐 확률이 높습니다. (퇴사 예측 확률: {probability:.1f}%)")