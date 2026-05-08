import plotly.express as px


def line_chart(df, x, y, title=None, color=None, height=350):
    fig = px.line(df, x=x, y=y, title=title, color=color)
    fig.update_layout(template="plotly_white", height=height, margin=dict(l=20, r=20, t=40, b=20))
    fig.update_traces(line=dict(width=2))
    return fig


def area_chart(df, x, y, title=None, height=350):
    fig = px.area(df, x=x, y=y, title=title)
    fig.update_layout(template="plotly_white", height=height, margin=dict(l=20, r=20, t=40, b=20))
    return fig


def bar_chart(df, x, y, title=None, height=350):
    fig = px.bar(df, x=x, y=y, title=title)
    fig.update_layout(template="plotly_white", height=height, margin=dict(l=20, r=20, t=40, b=20))
    return fig
