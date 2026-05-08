import streamlit as st


def render_sidebar():
    st.sidebar.title("T2‑HYDRO — Climate Intelligence")
    st.sidebar.caption("AI-driven drought analytics")
    region = st.sidebar.selectbox("Region / Project", ["Global", "California", "India", "Custom"], index=0)
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Controls**")
    timeframe = st.sidebar.selectbox("Timeframe", ["Last 12 months", "Last 24 months", "Last 36 months"], index=0)
    st.sidebar.markdown("---")
    st.sidebar.markdown("[Backend](/) • [Docs](https://example.com) • [GitHub](https://github.com)")
    return {"region": region, "timeframe": timeframe}
