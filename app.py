import streamlit as st
from model import predict_sla_risk

st.title("Predictive SLA Risk System")

tasks = st.number_input("Pending Tasks", 0)
staff = st.number_input("Available Staff", 0)

if st.button("Predict SLA Risk"):
    result = predict_sla_risk(tasks, staff)
    st.success(f"SLA Risk Level: {result}")
