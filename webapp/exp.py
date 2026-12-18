import streamlit as st
from datetime import time

st.title('Housing Price Prediction')

with st.sidebar:
    appointment = st.slider("Schedule your appointment:", value=(time(11, 30), time(12, 45)))

st.text(appointment)
st.write("You're scheduled for:", appointment)