import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Gaming Mental Health", page_icon="🎮", layout="centered")

# Custom CSS
st.markdown("""
    <style>
    .main { background-color: #0E1117; }
    h1 { text-align: center; color: #00F5D4; }
    .stButton>button {
        background-color: #00F5D4;
        color: black;
        border-radius: 12px;
        height: 3em;
        width: 100%;
        font-size: 18px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1>🎮 Gaming & Mental Health Predictor</h1>", unsafe_allow_html=True)
st.markdown("---")

# Inputs
col1, col2 = st.columns(2)

with col1:
    age = st.slider("👤 Age", 10, 60, 25)
    gaming_hours = st.slider("🎮 Daily Gaming Hours", 0.0, 12.0, 3.0)

with col2:
    sleep = st.slider("😴 Sleep Hours", 0.0, 12.0, 7.0)
    screen_time = st.slider("📱 Daily Screen Time (hrs)", 0.0, 15.0, 5.0)

st.markdown("---")

# Predict
if st.button("🔍 Predict Mental Health Risk"):

    # 🔥 New risk formula
    risk_score = (
        gaming_hours * 5 +
        (10 - sleep) * 5 +
        screen_time * 4
    )

    risk_score = min(max(int(risk_score), 0), 100)

    # Result
    if risk_score > 60:
        st.error(f"⚠️ High Risk ({risk_score}%)")
    else:
        st.success(f"✅ Low Risk ({risk_score}%)")

    # Risk Meter
    st.subheader("Risk Meter")
    st.progress(risk_score / 100)

    # Graph
    st.subheader("Your Lifestyle Overview")

    labels = ['Gaming', 'Sleep', 'Screen Time']
    values = [gaming_hours, sleep, screen_time]

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_title("User Input Analysis")
    st.pyplot(fig)

    # Tips
    st.info("💡 Tip: Reduce screen time, improve sleep, and balance gaming.")

st.markdown("---")
st.markdown("<center>Made with ❤️ for AI Project</center>", unsafe_allow_html=True)