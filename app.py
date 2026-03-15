import streamlit as st
import joblib
st.title(":red[Startup Profit Prediction]")
model = joblib.load("C:\\Users\\libin_urv2w13\\Desktop\\projects\\50-Startups-Project\\model.pkl")
scaler = joblib.load("C:\\Users\\libin_urv2w13\\Desktop\\projects\\50-Startups-Project\\scaler.pkl")
r_and_d_Spend = st.number_input("enter r and d spend") 
Administration_Spend = st.number_input("enter Administration_Spend") 
Marketing_Spend = st.number_input("enter Marketing Spend")
if st.button("CALCULATE PROFIT"):
    result = model.predict(scaler.transform([[r_and_d_Spend,Administration_Spend,Marketing_Spend]]))
    st.success(f"Startup profit: {result[0]}")