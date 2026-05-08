import streamlit as st
from pages import dashboard, prediction, forecasting, explainability, model_analysis
from components import sidebar as sb


PAGES = {
    "Home": dashboard,
    "Prediction": prediction,
    "Forecasting": forecasting,
    "Explainability": explainability,
    "Model Analysis": model_analysis,
}


def main():
    st.set_page_config(page_title="T2-HYDRO", layout="wide")
    controls = sb.render_sidebar()

    page = st.sidebar.radio("Navigation", list(PAGES.keys()))
    PAGES[page].app()


if __name__ == "__main__":
    main()
