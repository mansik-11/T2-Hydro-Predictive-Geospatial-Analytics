import os
import streamlit as st
from components import gauges
from components import api as api_client
import pandas as pd


def _backend_url():
    return os.environ.get("BACKEND_URL", "http://localhost:5000").rstrip("/")


def app():
    st.title("Prediction — Single Sample")
    st.markdown("Provide observed climate features to get drought probability and severity.")

    with st.form(key="prediction_form"):
        c1, c2, c3 = st.columns(3)
        precip = c1.slider("Rainfall (mm)", 0.0, 200.0, 25.0, help="Monthly rainfall")
        temp = c1.slider("Temperature (°C)", -10.0, 50.0, 25.0, help="Average temp")
        humidity = c2.slider("Humidity (%)", 0.0, 100.0, 50.0)
        wind = c2.number_input("Wind speed (m/s)", 0.0, 50.0, 3.0)
        solar = c3.number_input("Solar radiation (W/m²)", 0.0, 2000.0, 200.0)
        submitted = st.form_submit_button("Predict")

    if submitted:
        features = {"precip": precip, "temp": temp, "humidity": humidity, "wind": wind, "solar": solar}
        backend = _backend_url()
        payload = {"features": features}

        # basic validation
        if precip is None or temp is None:
            st.error("Missing required inputs")
            return

        with st.spinner("Requesting prediction..."):
            ok, data, msg, code = api_client.safe_post(f"{backend}/predict/", payload, timeout=8)

        if not ok:
            st.error("Prediction service unavailable: " + msg)
            # synthetic fallback for demo (non-intrusive)
            r = {"drought_probability": 0.42, "drought_severity": "Moderate", "confidence": 0.78}
            prob = float(r.get("drought_probability", 0.0))
            severity = r.get("drought_severity", "unknown")
            confidence = float(r.get("confidence", 0.0))
        else:
            # expect standardized backend response
            if data.get("status") == "success":
                r = data.get("result", {})
                prob = float(r.get("drought_probability", 0.0))
                severity = r.get("drought_severity", r.get("severity", "unknown"))
                confidence = float(r.get("confidence", 0.0))
            else:
                st.error("Prediction failed: " + (data.get("message") or "Unknown error"))
                return

            # layout results
            left, right = st.columns([1, 2])

            with left:
                st.subheader("Result")
                fig = gauges.gauge(prob, title="Drought Probability")
                st.plotly_chart(fig, use_container_width=True)
                st.metric("Severity", severity)

            with right:
                st.subheader("Confidence & Summary")
                st.progress(int(confidence * 100))
                st.markdown(f"**Confidence:** {confidence:.0%}")
                st.markdown("**Input summary**")
                df = pd.DataFrame([features])
                st.table(df.T)
                st.markdown("---")
                st.markdown("**Model notes**: Ensemble transfer-LSTM with calibration.")
        
