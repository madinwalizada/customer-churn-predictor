from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

model = joblib.load(Path(__file__).parent / "model.joblib")

st.title("Customer Churn Predictor")
st.write("Change the details to see how likely a customer is to leave.")

contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet service", ["Fiber optic", "DSL", "No"])
tenure = st.slider("Months as a customer", 0, 72, 3)
bill = st.slider("Monthly bill ($)", 18, 120, 90)

customer = pd.DataFrame({
    "tenure": [tenure],
    "MonthlyCharges": [bill],
    "Contract": [contract],
    "InternetService": [internet],
})
risk = model.predict_proba(customer)[0, 1]

st.metric("Risk of leaving", f"{risk:.0%}")
if risk >= 0.30:
    st.warning("At risk: consider making an offer to keep this customer.")
else:
    st.success("Lower risk: this customer is likely to stay.")