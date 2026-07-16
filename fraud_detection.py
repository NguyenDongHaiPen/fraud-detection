import streamlit as st
import pandas as pd
import joblib

# Load the trained machine learning pipeline
try:
    # Attempt to load using standard snake_case naming
    model = joblib.load('fraud_detection_model.pkl')
except FileNotFoundError:
    try:
        # Fallback to the exact spaced name mentioned in the transcript
        model = joblib.load('fraud_detection_model.pkl')
    except FileNotFoundError:
        # If no model file exists yet, we will define a placeholder or handle gracefully
        model = None

# App Title and Description
st.title("Fraud Detection Prediction App")

st.markdown("Please enter the transaction details and use the predict button")

st.divider()

# Input Fields
transaction_type = st.selectbox(
    "Transaction Type", 
    ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"]
)

amount = st.number_input("Amount", min_value=0.0, value=1000.0)

old_balance_org = st.number_input("Old Balance Sender", min_value=0.0, value=10000.0)

new_balance_org = st.number_input("New Balance Sender", min_value=0.0, value=9000.0)

old_balance_dest = st.number_input("Old Balance Receiver", min_value=0.0, value=0.0)

new_balance_dest = st.number_input("New Balance Receiver", min_value=0.0, value=0.0)

# Prediction Logic
if st.button("Predict"):
    if model is None:
        st.error("Model file ('fraud_detection_model.pkl') not found. Please ensure the model is trained and saved in the directory.")
    else:
        # Prepare input data matching the column names expected by the pipeline
        input_data = pd.DataFrame([{
            'type': transaction_type,
            'amount': amount,
            'oldbalanceOrg': old_balance_org,
            'newbalanceOrig': new_balance_org,
            'oldbalanceDest': old_balance_dest,
            'newbalanceDest': new_balance_dest
        }])
        
        # Get prediction
        prediction = model.predict(input_data)[0]
        
        # Display results
        st.subheader(f"Fraud Prediction: {prediction}")
        
        if prediction == 1:
            st.error("This transaction can be fraud")
        else:
            st.success("This transaction looks like it is not a fraud")
