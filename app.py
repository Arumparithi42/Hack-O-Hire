
import streamlit as st
import pickle
import pandas as pd

# Load the trained model
with open("xgb_credit_model.pkl", "rb") as f:
    model = pickle.load(f)

# Define feature names
FEATURES = [
    "RevolvingUtilizationOfUnsecuredLines",
    "age",
    "NumberOfTime30-59DaysPastDueNotWorse",
    "DebtRatio",
    "MonthlyIncome",
    "NumberOfOpenCreditLinesAndLoans",
    "NumberOfTimes90DaysLate",
    "NumberRealEstateLoansOrLines",
    "NumberOfTime60-89DaysPastDueNotWorse",
    "NumberOfDependents"
]

st.title("💳 Credit Risk Prediction App")
st.write("Enter customer details to predict default risk:")

# Input fields with integer/real placeholders
user_input = {}
user_input["RevolvingUtilizationOfUnsecuredLines"] = st.number_input(
    "Revolving Utilization (%)", min_value=0, max_value=100, value=30, step=1
) / 100.0  # convert to fraction

user_input["age"] = st.number_input("Age (years)", min_value=18, max_value=100, value=35, step=1)

user_input["NumberOfTime30-59DaysPastDueNotWorse"] = st.number_input(
    "Times 30-59 Days Past Due", min_value=0, max_value=20, value=0, step=1
)

user_input["DebtRatio"] = st.number_input("Debt Ratio (%)", min_value=0, max_value=500, value=40, step=1) / 100.0

user_input["MonthlyIncome"] = st.number_input("Monthly Income ($)", min_value=0, max_value=50000, value=5000, step=100)

user_input["NumberOfOpenCreditLinesAndLoans"] = st.number_input(
    "Open Credit Lines/Loans", min_value=0, max_value=50, value=8, step=1
)

user_input["NumberOfTimes90DaysLate"] = st.number_input(
    "Times 90+ Days Late", min_value=0, max_value=20, value=0, step=1
)

user_input["NumberRealEstateLoansOrLines"] = st.number_input(
    "Real Estate Loans/Lines", min_value=0, max_value=20, value=2, step=1
)

user_input["NumberOfTime60-89DaysPastDueNotWorse"] = st.number_input(
    "Times 60-89 Days Past Due", min_value=0, max_value=20, value=0, step=1
)

user_input["NumberOfDependents"] = st.number_input(
    "Number of Dependents", min_value=0, max_value=10, value=1, step=1
)

# Convert to DataFrame
input_df = pd.DataFrame([user_input], columns=FEATURES)

# Predict button
if st.button("Predict"):
    prob = model.predict_proba(input_df)[:, 1][0]
    pred = model.predict(input_df)[0]

    st.write("### Prediction Result")
    st.write(f"**Default Probability:** {prob:.2f}")
    st.write(f"**Prediction:** {'Default' if pred == 1 else 'No Default'}")

# Run in jupyter terminal : streamlit run app.py