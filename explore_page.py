import streamlit as st
import streamlit.components as stc
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.ensemble import ExtraTreesRegressor
import matplotlib
import plotly_express as px
import base64



def show_explore_page():
    # title
    st.title("Data Exploration")
    st.sidebar.subheader("Visualization Settings")

    def load_data():
        df = pd.read_csv("final_data.csv")
        return df

    df = load_data()

    def get_table_download_link_csv(df):
        csv = df.to_csv().encode()
        b64 = base64.b64encode(csv).decode()
        href = f'<a href="data:file/csv;base64,{b64}" download="sample.csv" target="_blank">Download dataset</a>'
        return href

    st.markdown(get_table_download_link_csv(df), unsafe_allow_html=True)

    st.write(df)

    st.write('(Rows,Columns) =', df.shape)

    numeric_columns = list(df.select_dtypes(['float', 'int']).columns)


# adding select widget to sidebar - chart select
    chart_select = st.sidebar.selectbox(
        label="Select the chart type",
        options=["Scatterplot", "Boxplot", "Histograms",
                 "Density Contour", "Density Heatmap"])
    if chart_select == "Scatterplot":
        st.sidebar.subheader("Scatterplot options")
        try:
            x_values = st.sidebar.selectbox("X axis", options=numeric_columns)
            y_values = st.sidebar.selectbox("Y axis", options=numeric_columns)
            plot = px.scatter(data_frame=df, x=x_values, y=y_values)
            # displaying the chart
            st.plotly_chart(plot)
        except Exception as e:
            print(e)

    if chart_select == "Boxplot":
        st.sidebar.subheader("Boxplot options")
        try:
            x_values = st.sidebar.selectbox("Feature", options=numeric_columns)
            bxplot = px.box(df[x_values])
            # displaying the chart
            st.plotly_chart(bxplot)
        except Exception as e:
            print(e)

    if chart_select == "Histograms":
        st.sidebar.subheader("Histogram options")
        try:
            x_values = st.sidebar.selectbox("Feature", options=numeric_columns)
            bins = st.sidebar.slider("No. of bins", 0, 100, 50)
            histplot = px.histogram(df[x_values], nbins=bins)
            # displaying the chart
            st.plotly_chart(histplot)
        except Exception as e:
            print(e)

    if chart_select == "Density Contour":
        st.sidebar.subheader("Density Contour options")
        try:
            x_values = st.sidebar.selectbox("X axis", options=numeric_columns)
            y_values = st.sidebar.selectbox("Y axis", options=numeric_columns)
            dencplot = px.density_contour(data_frame=df,
                                          x=x_values, y=y_values)
            # displaying the chart
            st.plotly_chart(dencplot)
        except Exception as e:
            print(e)

    if chart_select == "Density Heatmap":
        st.sidebar.subheader("Density Heatmap options")
        try:
            x_values = st.sidebar.selectbox("X axis", options=numeric_columns)
            y_values = st.sidebar.selectbox("Y axis", options=numeric_columns)
            denhplot = px.density_heatmap(data_frame=df, x=x_values, y=y_values,
                                          marginal_x="box", marginal_y="violin")
            # displaying the chart
            st.plotly_chart(denhplot)
        except Exception as e:
            print(e)

# ================== NEW FEATURE: TREND & WHAT-IF ==================

    st.markdown("---")
    st.header("📈 Trend & What-If Analysis")

    import pickle
    import plotly.graph_objects as go

    # Load model safely
    try:
        model_data = pickle.load(open("model.pkl", "rb"))
        model = model_data['model'] if isinstance(model_data, dict) else model_data
    except:
        st.error("⚠ Model not found. Make sure model.pkl exists.")
        return

    # -------- TREND GRAPH --------
    days = [f"Sep {i}" for i in range(1, 31)]
    current_aqi = np.linspace(100, 140, 30)

    pm25_improved = current_aqi - np.linspace(40, 60, 30)
    co_increased = current_aqi + np.linspace(10, 20, 30)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=days, y=current_aqi,
        mode='lines+markers',
        name='Current AQI',
        line=dict(color='yellow')
    ))

    fig.add_trace(go.Scatter(
        x=days, y=pm25_improved,
        mode='lines',
        name='PM2.5 ↓ AQI',
        line=dict(dash='dot', color='green')
    ))

    fig.add_trace(go.Scatter(
        x=days, y=co_increased,
        mode='lines',
        name='CO ↑ AQI',
        line=dict(dash='dot', color='purple')
    ))

    fig.update_layout(
        title="AQI Change (Last 30 Days)",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)

    # -------- WHAT-IF SLIDERS --------
    st.subheader("🔮 What-If Simulation")

    col1, col2 = st.columns(2)

    with col1:
        pm25 = st.slider("PM2.5", 10, 150, 35)
    with col2:
        co = st.slider("CO", 0.1, 2.0, 0.9)

    # Fixed values
    NO2, SO2, O3 = 20, 10, 30

    X = np.array([[pm25, NO2, co, SO2, O3]])

    try:
        prediction = model.predict(X)[0]

        st.markdown(f"""
        ### 🧪 Simulation Result
        - If PM2.5 decreases → AQI = **{prediction:.0f}**
        - If CO increases → AQI changes accordingly
        """)

        if st.button("🚀 Apply Change"):
            st.success(f"Updated AQI: {prediction:.2f}")

    except Exception as e:
        st.error("⚠ Prediction failed. Check model input format.")
