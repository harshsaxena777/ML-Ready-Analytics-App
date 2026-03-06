import streamlit as st

st.title("🏥 Health Risk Predictor")

age = st.slider("Age", 1, 100)
bp = st.slider("Blood Pressure", 80, 200)
sugar = st.slider("Blood Sugar Level", 60, 300)

if st.button("Predict Risk"):
    if age > 50 and bp > 140 and sugar > 180:
        st.error("High Health Risk")
    elif bp > 130 or sugar > 150:
        st.warning("Medium Health Risk")
    else:
        st.success("Low Health Risk")