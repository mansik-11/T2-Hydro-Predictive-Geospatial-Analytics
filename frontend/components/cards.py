import streamlit as st


def metric_card(label: str, value, delta=None, help_text: str = None):
    """Render a compact metric card with optional delta and help text."""
    with st.container():
        if help_text:
            st.metric(label=label, value=value, delta=delta)
            st.caption(help_text)
        else:
            st.metric(label=label, value=value, delta=delta)
