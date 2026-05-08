import os
import streamlit as st
from components import charts
from components import api as api_client
import pandas as pd


def _backend_url():
    return os.environ.get("BACKEND_URL", "http://localhost:5000").rstrip("/")


def _synthetic_explanation():
    data = [
        {"feature": "precip", "contribution": -0.22},
        {"feature": "temp", "contribution": 0.18},
        {"feature": "humidity", "contribution": -0.05},
        {"feature": "soil_moisture", "contribution": -0.12},
    ]
    return pd.DataFrame(data)


def app():
    st.title("Explainability")
    st.markdown("Understand model decisions with feature contributions and local explanations.")

    # input
    with st.expander("Input sample features", expanded=True):
        c1, c2, c3 = st.columns(3)
        precip = c1.number_input("Precip (mm)", value=10.0)
        temp = c1.number_input("Temp (°C)", value=25.0)
        humidity = c2.number_input("Humidity (%)", value=50.0)
        soil = c2.number_input("Soil moisture", value=0.2)

    if st.button("Explain sample"):
        backend = _backend_url()
        payload = {"features": {"precip": precip, "temp": temp, "humidity": humidity, "soil_moisture": soil}}
        ok, res, msg, code = api_client.safe_post(f"{backend}/explain/", payload, timeout=6)

        if not ok:
            st.error("Explainability service unavailable: " + msg)
            df = _synthetic_explanation()
        else:
            if res.get("status") == "success":
                df = pd.DataFrame(res.get("result", {}).get("local_explanation", []))
            else:
                st.error("Explainability failed: " + (res.get("message") or "Unknown"))
                df = _synthetic_explanation()

        # Render explanations
        tabs = st.tabs(["Local", "Global"])
        with tabs[0]:
            st.subheader("Local feature contributions")
            try:
                if not df.empty:
                    fig = charts.bar_chart(df.sort_values("contribution"), x="feature", y="contribution", title="Feature contributions")
                    st.plotly_chart(fig, use_container_width=True)
                    st.table(df)
                else:
                    st.info("No local explanation available")
            except Exception:
                st.error("Unable to render explanation chart")

        with tabs[1]:
            st.subheader("Global importance (example)")
            # synthetic global importances
            gdf = pd.DataFrame({"feature": ["precip", "temp", "soil_moisture", "humidity"], "importance": [0.42, 0.31, 0.18, 0.09]})
            fig2 = charts.bar_chart(gdf, x="feature", y="importance", title="Global feature importance")
            st.plotly_chart(fig2, use_container_width=True)
            st.write("Interpretation: Lower precipitation and soil moisture contribute negatively to drought risk; higher temperature increases risk.")
