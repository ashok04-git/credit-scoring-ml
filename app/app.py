
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Load trained model
BASE_DIR = Path(__file__).resolve().parent.parent
model = joblib.load(BASE_DIR / "models" / "credit_scoring_model.pkl")
st.title("Credit Scoring Prediction System")
st.write("Predict whether a customer is creditworthy based on financial information.")

st.header("Customer Information")

age = st.number_input("Age", min_value=18, max_value=100, value=30)
annual_income = st.number_input("Annual Income", min_value=0, value=70000)
employment_years = st.number_input("Employment Years", min_value=0.0, value=5.0)
loan_amount = st.number_input("Loan Amount", min_value=0, value=12000)
dti_ratio = st.number_input("DTI Ratio", min_value=0.0, max_value=1.0, value=0.20)
revolving_utilization_pct = st.number_input(
    "Revolving Utilization (%)",
    min_value=0.0,
    max_value=100.0,
    value=20.0
)
open_credit_lines = st.number_input("Open Credit Lines", min_value=0, value=7)
total_credit_limit = st.number_input("Total Credit Limit", min_value=0, value=50000)
late_payments_1yr = st.number_input("Late Payments (1 Year)", min_value=0, value=0)
delinquent_accounts_2yrs = st.number_input(
    "Delinquent Accounts (2 Years)",
    min_value=0,
    value=0
)
bankruptcies = st.number_input("Bankruptcies", min_value=0, value=0)
credit_score = st.number_input(
    "Credit Score",
    min_value=300,
    max_value=850,
    value=750
)

if st.button("Predict Creditworthiness"):

    # Feature engineering
    loan_to_income_ratio = loan_amount / annual_income if annual_income > 0 else 0

    high_utilization = int(revolving_utilization_pct > 30)

    # Create input DataFrame
    customer = pd.DataFrame({
        "age": [age],
        "annual_income": [annual_income],
        "employment_years": [employment_years],
        "loan_amount": [loan_amount],
        "dti_ratio": [dti_ratio],
        "revolving_utilization_pct": [revolving_utilization_pct],
        "open_credit_lines": [open_credit_lines],
        "total_credit_limit": [total_credit_limit],
        "late_payments_1yr": [late_payments_1yr],
        "delinquent_accounts_2yrs": [delinquent_accounts_2yrs],
        "bankruptcies": [bankruptcies],
        "credit_score": [credit_score],
        "loan_to_income_ratio": [loan_to_income_ratio],
        "high_utilization": [high_utilization]
    })

    # Prediction
    prediction = model.predict(customer)[0]
    probability = model.predict_proba(customer)[0]

    creditworthy_probability = probability[1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Creditworthy")
    else:
        st.error("High Risk")

    st.write(
        f"Creditworthy Probability: {creditworthy_probability:.2%}"
    )
