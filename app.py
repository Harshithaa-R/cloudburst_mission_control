
import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="Mission Control — Cloudburst Early Warning", page_icon="🛰️", layout="wide")

st.markdown("""
<style>
body {
    background: #000814;
    color: #b3e6ff;
}
h1, h2, h3 {
    text-shadow: 0 0 20px #00b4d8;
}
.control-panel {
    background: rgba(0, 15, 30, 0.7);
    padding: 20px;
    border-radius: 20px;
    border: 1px solid #00b4d8;
    box-shadow: 0 0 25px #0096c7;
}
.glow-card {
    background: rgba(10, 25, 47, 0.65);
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #00eaff;
    box-shadow: 0 0 20px #00eaff;
}
.metric-text {
    font-size: 32px;
    font-weight: bold;
    text-shadow: 0 0 15px #00eaff;
}
</style>
""", unsafe_allow_html=True)

st.title("🛰️ Mission Control Dashboard — Cloudburst Early Warning System")
st.markdown("### Real-time atmospheric anomaly detection")

with open("model.pkl","rb") as f:
    model = pickle.load(f)

col1, col2 = st.columns([1,2])

with col1:
    st.markdown("<div class='control-panel'>", unsafe_allow_html=True)
    st.subheader("Atmospheric Input Controls")
    humidity = st.slider("Humidity (%)", 0, 100, 70)
    temp = st.slider("Temperature (°C)", -10, 50, 25)
    pressure = st.slider("Pressure (hPa)", 900, 1100, 1000)
    wind = st.slider("Wind Speed (m/s)", 0, 40, 5)
    cloud = st.slider("Cloud Cover (%)", 0, 100, 80)
    st.markdown("</div>", unsafe_allow_html=True)

x = np.array([[humidity/100, temp/50, (pressure-900)/200, wind/40, cloud/100]])
pred = model.predict(x)[0]
prob = model.predict_proba(x)[0][1]

alert = "🟢 SAFE"
if prob > 0.7:
    alert = "🔴 HIGH RISK"
elif prob > 0.4:
    alert = "🟠 MODERATE RISK"

with col2:
    st.markdown("<div class='glow-card'>", unsafe_allow_html=True)
    st.subheader("Cloudburst Threat Assessment")
    st.markdown(f"<p class='metric-text'>{alert}</p>", unsafe_allow_html=True)
    st.progress(float(prob))
    st.markdown(f"### Probability Index: **{prob:.2f}**")
    st.markdown("</div>", unsafe_allow_html=True)
