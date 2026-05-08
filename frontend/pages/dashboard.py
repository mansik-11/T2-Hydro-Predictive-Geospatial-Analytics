import os
import requests
from components import api as api_client
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
from dateutil.relativedelta import relativedelta
from components import charts
from components import cards


def _backend_url():
    url = os.getenv("BACKEND_URL", "http://localhost:5000")
    return url.rstrip("/")


def _post_json(url, payload, timeout=6):
    # Deprecated: use components.api.safe_post for robust handling
    from components import api as api_client
    ok, data, msg, code = api_client.safe_post(url, payload, timeout=timeout)
    if not ok:
        return {"error": msg}
    return data


def _sample_timeseries(periods=36):
    # simple synthetic monthly series for visuals
    try:
        # build stable list of month-end dates to avoid pandas freq inconsistencies across versions
        end = pd.Timestamp.today()
        dates = [end - relativedelta(months=(periods - 1 - i)) for i in range(periods)]

        rain = (np.sin(np.linspace(0, 6.28, periods)) * 20 + 50).round(1).tolist()
        drought = np.clip(np.linspace(0.2, 0.7, periods) + np.random.randn(periods) * 0.05, 0, 1).round(2).tolist()
        temp = (np.linspace(15, 30, periods) + np.random.randn(periods)).round(1).tolist()

        # defensive: ensure all arrays equal length
        lengths = [len(dates), len(rain), len(drought), len(temp)]
        min_len = min(lengths)
        if len(set(lengths)) != 1:
            # truncate to smallest length
            dates = dates[:min_len]
            rain = rain[:min_len]
            drought = drought[:min_len]
            temp = temp[:min_len]

        df = pd.DataFrame({
            "date": pd.to_datetime(dates),
            "rainfall": rain,
            "drought_prob": drought,
            "temperature": temp,
        })
        return df
    except Exception:
        # return an empty DataFrame instead of raising to keep the UI stable
        return pd.DataFrame({"date": [], "rainfall": [], "drought_prob": [], "temperature": []})


def app():
    # Hero
    with st.container():
        st.title("T2‑HYDRO — Climate Intelligence")
        st.markdown("""
        **AI-driven drought risk analytics** — Transfer learning models with explainability.
        Clean, recruiter-ready dashboard showing key climate KPIs, trends and model health.
        """)

    backend = _backend_url()

    # KPI row
    k1, k2, k3, k4 = st.columns([1, 1, 1, 1])
    df = _sample_timeseries(24)

    # Drought probability (latest)
    latest_prob = df["drought_prob"].iloc[-1]
    cards.metric_card("Drought Probability", f"{latest_prob:.0%}", delta=f"{(latest_prob - df['drought_prob'].iloc[-2]):+.0%}", help_text="Estimated probability of drought in the selected region")

    # Average rainfall
    avg_rain = df["rainfall"].mean()
    cards.metric_card("Avg. Rainfall (mm)", f"{avg_rain:.1f}", delta=None, help_text="Average monthly rainfall")

    # Temperature trend
    temp_trend = df["temperature"].iloc[-1] - df["temperature"].iloc[0]
    cards.metric_card("Temperature (Δ)", f"{temp_trend:+.1f}°C", delta=None, help_text="Change over timeframe")

    # Forecast confidence (synthetic)
    conf = 0.78
    cards.metric_card("Forecast Confidence", f"{conf:.0%}", delta=None, help_text="Model ensemble confidence")

    st.markdown("---")

    # Visualizations
    with st.container():
        st.subheader("Trends & Patterns")
        col_a, col_b = st.columns((2, 1))

        with col_a:
            fig1 = charts.line_chart(df, x="date", y="rainfall", title="Monthly Rainfall (mm)")
            fig2 = charts.line_chart(df, x="date", y="drought_prob", title="Drought Probability Trend")
            st.plotly_chart(fig1, use_container_width=True)
            st.plotly_chart(fig2, use_container_width=True)

        with col_b:
            fig3 = charts.line_chart(df, x="date", y="temperature", title="Temperature (°C)")
            st.plotly_chart(fig3, use_container_width=True)

    st.markdown("---")

    # Backend & Model status
    with st.container():
        st.subheader("System Status")
        c1, c2, c3 = st.columns(3)
        ok, data, msg, code = api_client.safe_get(f"{backend}/health", timeout=3)
        status = data.get("status") if ok and isinstance(data, dict) else "unreachable"

        with c1:
            st.metric("API Health", status)
        with c2:
            st.metric("Model Status", "deployed" if ok else "offline")
        with c3:
            st.metric("Last Update", "notified")

    st.caption(f"Backend URL: {backend}")
