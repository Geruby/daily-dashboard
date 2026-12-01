import pandas as pd
import plotly.express as px
from plotly.graph_objects import Figure


def category_breakdown(df: pd.DataFrame) -> Figure:
    totals = df.groupby("category", as_index=False)["amount"].sum()
    fig = px.pie(totals, names="category", values="amount", hole=0.5)
    fig.update_traces(textinfo="percent+label")
    fig.update_layout(showlegend=False, margin=dict(t=10, b=10, l=10, r=10))
    return fig


def monthly_trend(df: pd.DataFrame) -> Figure:
    monthly = (
        df.assign(month=df["spent_on"].dt.to_period("M").dt.to_timestamp())
        .groupby("month", as_index=False)["amount"]
        .sum()
    )
    fig = px.bar(monthly, x="month", y="amount")
    fig.update_layout(
        xaxis_title=None, yaxis_title=None, margin=dict(t=10, b=10, l=10, r=10)
    )
    return fig


def daily_spending(df: pd.DataFrame) -> Figure:
    daily = df.groupby("spent_on", as_index=False)["amount"].sum()
    fig = px.line(daily, x="spent_on", y="amount", markers=True)
    fig.update_layout(
        xaxis_title=None, yaxis_title=None, margin=dict(t=10, b=10, l=10, r=10)
    )
    return fig
