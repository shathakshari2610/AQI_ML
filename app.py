import streamlit as st
from prediction import show_predict_page


# 🎨 PREMIUM UI THEME (CLEAN + GLASS)
st.markdown("""
<style>

/* -------- MAIN BACKGROUND -------- */
.stApp {
    background: radial-gradient(circle at top, #0f172a, #020617);
    color: #e2e8f0;
}

/* -------- SIDEBAR -------- */
section[data-testid="stSidebar"] {
    background: rgba(15,23,42,0.95);
}

/* -------- GLASS CARD EFFECT -------- */
.glass {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    border-radius: 15px;
    padding: 20px;
    border: 1px solid rgba(255,255,255,0.1);
    margin-bottom: 15px;
}

/* -------- BUTTONS -------- */
div.stButton > button {
    background: linear-gradient(90deg,#3b82f6,#06b6d4);
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    font-weight: 500;
}

div.stButton > button:hover {
    background: linear-gradient(90deg,#2563eb,#0891b2);
}

/* -------- HEADINGS -------- */
h1, h2, h3 {
    color: #f8fafc;
}

/* -------- METRICS -------- */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.05);
    border-radius: 10px;
    padding: 10px;
}

/* -------- INPUTS -------- */
input {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 6px !important;
}

/* -------- SLIDER -------- */
.stSlider {
    color: #3b82f6;
}

</style>
""", unsafe_allow_html=True)


# 🚀 HEADER
st.markdown("""
<h1 style='text-align:center;
font-weight:600;
letter-spacing:1px'>
🌍 Smart Air Quality Dashboard
</h1>
<p style='text-align:center;color:#94a3b8'>
AI-powered Air Quality Prediction & Analysis
</p>
""", unsafe_allow_html=True)


# 🔹 SIDEBAR NAVIGATION
st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Go to", ["Predict AQI"])

# 🔹 PAGE ROUTING
if page == "Predict AQI":
    st.markdown("### 🌫️ Welcome to AQI Prediction System")
    show_predict_page()