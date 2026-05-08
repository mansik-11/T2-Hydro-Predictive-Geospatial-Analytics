import streamlit as st
import pandas as pd
from components import charts
import plotly.express as px


def app():
    st.title("Model Analysis & Comparison")

    # Metrics table
    st.subheader("Summary Metrics")
    try:
        df = pd.DataFrame([
            {"model": "RandomForest", "RMSE": 0.12, "MAE": 0.08, "R2": 0.81, "F1": 0.73},
            {"model": "XGBoost", "RMSE": 0.10, "MAE": 0.07, "R2": 0.85, "F1": 0.76},
            {"model": "LSTM", "RMSE": 0.09, "MAE": 0.06, "R2": 0.86, "F1": 0.78},
            {"model": "Transfer-LSTM", "RMSE": 0.08, "MAE": 0.05, "R2": 0.89, "F1": 0.81},
        ])
        st.dataframe(df.set_index("model"))
    except Exception:
        st.error("Unable to load model metrics")

    st.markdown("---")

    # Comparison charts
    st.subheader("Training Curves")
    epochs = list(range(1, 21))
    loss_rf = [0.5 / e for e in epochs]
    loss_xgb = [0.45 / e for e in epochs]
    loss_lstm = [0.4 / e for e in epochs]
    loss_tlstm = [0.35 / e for e in epochs]
    try:
        tdf = pd.DataFrame({"epoch": epochs, "RandomForest": loss_rf, "XGBoost": loss_xgb, "LSTM": loss_lstm, "Transfer-LSTM": loss_tlstm})
        fig = px.line(tdf, x="epoch", y=["RandomForest", "XGBoost", "LSTM", "Transfer-LSTM"], labels={"value": "Loss"}, title="Training Loss (example)")
        fig.update_layout(template="plotly_white")
        st.plotly_chart(fig, use_container_width=True)
    except Exception:
        st.error("Unable to render training curves")

    st.markdown("---")
    st.subheader("Prediction Comparison")
    # sample predictions vs ground truth
    import numpy as np
    x = list(range(50))
    truth = np.sin(np.linspace(0, 6.28, 50))
    pred = truth + np.random.randn(50) * 0.1
    try:
        pdf = pd.DataFrame({"x": x, "truth": truth, "prediction": pred})
        fig2 = charts.line_chart(pdf, x="x", y=["truth", "prediction"], title="Predictions vs Ground Truth")
        st.plotly_chart(fig2, use_container_width=True)
    except Exception:
        st.error("Unable to render prediction comparison chart")

    st.caption("Metrics are example placeholders — replace with real evaluation outputs from training runs.")
