import plotly.graph_objects as go


def gauge(value: float, title: str = "Gauge"):
    # expect value in [0,1]
    v = max(0.0, min(1.0, value)) * 100
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=v,
        number={'suffix': '%'},
        title={"text": title},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#1f77b4"},
            "steps": [
                {"range": [0, 30], "color": "#2ca02c"},
                {"range": [30, 60], "color": "#ffae42"},
                {"range": [60, 100], "color": "#d62728"}
            ]
        }
    ))
    fig.update_layout(template="plotly_white", margin=dict(l=0, r=0, t=40, b=0), height=280)
    return fig
