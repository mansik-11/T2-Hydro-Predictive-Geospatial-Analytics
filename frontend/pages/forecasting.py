import os
import streamlit as st
from components import charts
from components import api as api_client
import pandas as pd


def _backend_url():
    return os.environ.get("BACKEND_URL", "http://localhost:5000").rstrip("/")


def _synthetic_forecast(horizon=12):
    import numpy as np
    idx = pd.date_range(start=pd.Timestamp.today(), periods=horizon, freq="M")
    prob = np.clip(0.3 + 0.02 * np.arange(horizon) + np.random.randn(horizon) * 0.03, 0, 1)
    df = pd.DataFrame({"date": idx, "drought_prob": prob})
    return df


def app():
    st.title("Forecasting")
    st.markdown("Multi-step drought probability forecasts and horizon analysis.")

    col1, col2 = st.columns([3, 1])
    with col1:
        horizon = st.slider("Forecast horizon (months)", 3, 36, 12)
    with col2:
        show_ci = st.checkbox("Show confidence intervals", value=True)

    if st.button("Run Forecast"):
        backend = _backend_url()
        payload = {"horizon": int(horizon), "base": 0.3}
        ok, data, msg, code = api_client.safe_post(f"{backend}/forecast/", payload, timeout=10)

        if not ok:
            # fallback synthetic forecast
            series_df = _synthetic_forecast(horizon)
            fig = charts.line_chart(series_df, x="date", y="drought_prob", title="Forecasted Drought Probability")
            st.plotly_chart(fig, use_container_width=True)
            st.info("Displayed a synthetic forecast due to backend issue: " + msg)
        else:
            result = data.get("result") or data
            series = result.get("drought_probability_series")
            dates = result.get("dates")

            if not series:
                st.error("Forecast unavailable from server")
            else:
                try:
                    df = pd.DataFrame({"drought_prob": series})
                    if dates:
                        df["date"] = pd.to_datetime(dates)
                    else:
                        df["date"] = pd.date_range(start=pd.Timestamp.today(), periods=len(series), freq="ME")
                    fig = charts.line_chart(df, x="date", y="drought_prob", title="Forecasted Drought Probability")
                    st.plotly_chart(fig, use_container_width=True)
                except Exception as e:
                    st.error("Unable to render forecast chart")

    # Insights
    st.markdown("---")
    st.subheader("Forecast Insights")
    st.write("- Trend: Mildly increasing risk over the forecast horizon.")
    st.write("- Interpretation: Monitor rainfall anomalies and soil moisture for early interventions.")
