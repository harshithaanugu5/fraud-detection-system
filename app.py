import streamlit as st
import pandas as pd
import joblib

# 1. Load the trained brain
@st.cache_resource # This keeps the app fast by loading the model only once
def load_model():
    return joblib.load('models/fraud_model.pkl')

model = load_model()

st.title("🛡️ Sentinel: AI Fraud Auditor")

# 2. Sidebar Inputs for the User
st.sidebar.header("Transaction Details")
amount = st.sidebar.number_input("Amount ($)", min_value=0.0, value=5000.0)
old_bal = st.sidebar.number_input("Sender Old Balance", min_value=0.0, value=5000.0)
new_bal = st.sidebar.number_input("Sender New Balance", min_value=0.0, value=0.0)
hour = st.sidebar.slider("Hour of Day (0-23)", 0, 23, 12)

# 3. Prediction Logic
if st.button("Run AI Audit"):
    # Calculate the engineering features we taught the model
    error_org = new_bal + amount - old_bal
    # For this simple demo, we'll assume a standard destination error of 0
    
    # Create the exact DataFrame structure the model expects
    # Order: ['amount', 'oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest', 'errorBalanceOrg', 'errorBalanceDest', 'hour']
    input_df = pd.DataFrame([[
        amount, old_bal, new_bal, 0.0, amount, error_org, 0.0, hour
    ]], columns=['amount', 'oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest', 'errorBalanceOrg', 'errorBalanceDest', 'hour'])

    # Get Prediction
    prediction = model.predict(input_df)[0]
    prob = model.predict_proba(input_df)[0][1]

    if prediction == 1 or prob > 0.5:
        st.error(f"🚨 **FRAUD ALERT:** {prob*100:.1f}% Risk Score")
        st.warning("Action: Immediate freeze recommended for this account.")
    else:
        st.success(f"✅ **SECURE:** {prob*100:.1f}% Risk Score")