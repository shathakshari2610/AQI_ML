import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor

# ---------------- UI FIX ----------------
st.markdown("""
<style>
label {
    color: #e2e8f0 !important;
    font-size: 14px !important;
    font-weight: 500;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TEMP MODEL (NO PICKLE ERROR) ----------------
X_train = np.array([
    [35, 20, 0.8, 10, 25],
    [80, 40, 1.5, 15, 50],
    [20, 10, 0.3, 5, 15],
    [100, 50, 2.0, 20, 60]
])

y_train = np.array([70, 140, 40, 180])

model = RandomForestRegressor()
model.fit(X_train, y_train)

# ---------------- AQI CATEGORY ----------------
def get_aqi_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"

# ---------------- HEALTH ADVICE ----------------
def health_advice(category):
    advice = {
        "Good": "Air quality is satisfactory. Great time for outdoor activities.",
        "Moderate": "Air quality is acceptable. Sensitive individuals should be cautious.",
        "Unhealthy for Sensitive Groups": "Children, elderly and asthma patients should limit outdoor exposure.",
        "Unhealthy": "Avoid prolonged outdoor activities. Consider wearing a mask.",
        "Very Unhealthy": "Stay indoors as much as possible.",
        "Hazardous": "Emergency! Avoid going outside completely."
    }
    return advice.get(category, "")

# ---------------- RISK LEVEL ----------------
def risk_level(aqi):
    if aqi <= 50:
        return "Low Risk"
    elif aqi <= 150:
        return "Medium Risk"
    else:
        return "High Risk"

# ---------------- SMART SUGGESTION ----------------
def smart_suggestion(PM25, NO2, CO, SO2, O3):
    pollutants = {
        "PM2.5": PM25,
        "NO2": NO2,
        "CO": CO,
        "SO2": SO2,
        "O3": O3
    }
    highest = max(pollutants, key=pollutants.get)

    suggestions = {
        "PM2.5": "Reduce PM2.5 → avoid dust & traffic.",
        "NO2": "Reduce NO2 → limit vehicle pollution.",
        "CO": "Reduce CO → avoid closed polluted spaces.",
        "SO2": "Reduce SO2 → control industrial emissions.",
        "O3": "Reduce O3 → avoid sunlight exposure."
    }

    return f"💡 Main pollutant: {highest}. {suggestions[highest]}"

# ---------------- MAIN FUNCTION ----------------
def show_predict_page():

    st.markdown("<h1 style='text-align:center'>🌍 AQI Prediction</h1>", unsafe_allow_html=True)
    st.write("### Enter pollutant levels")

    # -------- INPUTS --------
    col1, col2 = st.columns(2)

    with col1:
        PM25 = st.slider("PM2.5", 0.0, 120.0, 35.0)
        NO2  = st.slider("NO2", 0.0, 60.0, 20.0)

    with col2:
        SO2  = st.slider("SO2", 0.0, 25.0, 10.0)
        O3   = st.slider("O3", 0.0, 65.0, 25.0)

    CO = st.slider("CO", 0.0, 3.0, 0.8)

    # -------- SESSION STATE --------
    if "prediction" not in st.session_state:
        st.session_state.prediction = None

    if "new_pred" not in st.session_state:
        st.session_state.new_pred = None

    # -------- PREDICT BUTTON --------
    if st.button("🚀 Predict AQI"):
        X = np.array([[PM25, NO2, CO, SO2, O3]])
        prediction = model.predict(X)[0]

        st.session_state.prediction = prediction
        st.session_state.new_pred = None

    # -------- SHOW RESULTS --------
    if st.session_state.prediction is not None:

        prediction = st.session_state.prediction
        category = get_aqi_category(prediction)
        risk = risk_level(prediction)

        st.markdown(f"## 📊 AQI: {prediction:.0f}")
        st.success(f"🌍 Category: {category}")
        st.info(f"Risk Level: {risk}")
        st.warning(f"🩺 {health_advice(category)}")

        # SMART SUGGESTION
        st.info(smart_suggestion(PM25, NO2, CO, SO2, O3))

        # -------- VISUALIZATION --------
        st.markdown("## 📈 Pollutant Analysis")

        pollutants = ["PM2.5", "NO2", "CO", "SO2", "O3"]
        values = [PM25, NO2, CO, SO2, O3]

        plt.style.use("dark_background")

        # BAR
        fig1, ax1 = plt.subplots()
        sns.barplot(x=pollutants, y=values, ax=ax1)
        ax1.set_title("Pollutant Levels")
        st.pyplot(fig1)

        # PIE
        fig2, ax2 = plt.subplots()
        ax2.pie(values, labels=pollutants, autopct='%1.1f%%')
        ax2.set_title("Pollutant Contribution")
        st.pyplot(fig2)

        # LINE
        fig3, ax3 = plt.subplots()
        ax3.plot(pollutants, values, marker="o")
        ax3.set_title("Trend")
        ax3.grid(True)
        st.pyplot(fig3)

        # -------- TREND + WHAT-IF --------
        st.markdown("## 📈 Trend & What-If")

        col1, col2 = st.columns([2,1])

        # TREND GRAPH
        with col1:
            days = list(range(1, 11))
            base = np.linspace(prediction-20, prediction+20, 10)

            fig, ax = plt.subplots()
            ax.plot(days, base, marker='o', label="AQI Trend")
            ax.set_title("AQI Trend")
            ax.legend()
            st.pyplot(fig)

        # WHAT-IF
        with col2:
            st.markdown("### 🔮 What-If")

            new_PM25 = st.slider("PM2.5 (What-If)", 0.0, 120.0, PM25)
            new_CO   = st.slider("CO (What-If)", 0.0, 3.0, CO)

            if st.button("Apply Change"):
                new_X = np.array([[new_PM25, NO2, new_CO, SO2, O3]])
                st.session_state.new_pred = model.predict(new_X)[0]

            if st.session_state.new_pred is not None:
                st.success(f"🔁 New AQI: {st.session_state.new_pred:.0f}")

                st.markdown(f"**Old AQI:** {prediction:.0f}")
                st.markdown(f"**New AQI:** {st.session_state.new_pred:.0f}")

                delta = st.session_state.new_pred - prediction
                st.info(f"📊 AQI Change: {delta:+.2f}")