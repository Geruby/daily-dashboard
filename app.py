from datetime import date, timedelta

import streamlit as st

from expense_dashboard import charts, repository
from expense_dashboard.database import init_db

st.set_page_config(page_title="Daily Dashboard", page_icon="💸", layout="wide")
init_db()

categories = repository.list_categories()
category_ids = {name: cat_id for cat_id, name in categories}

# --- Sidebar: alta de gastos ---
with st.sidebar:
    st.header("New expense")
    with st.form("add_expense", clear_on_submit=True):
        amount = st.number_input("Amount", min_value=0.0, step=1.0, format="%.2f")
        category = st.selectbox("Category", list(category_ids))
        spent_on = st.date_input("Date", value=date.today(), max_value=date.today())
        description = st.text_input("Description")
        submitted = st.form_submit_button("Add", width="stretch")

    if submitted:
        if amount <= 0:
            st.error("Amount must be greater than zero.")
        else:
            repository.add_expense(amount, description, category_ids[category], spent_on)
            st.success("Expense added.")

# --- Filtro de periodo ---
st.title("Daily Dashboard")
default_start = date.today() - timedelta(days=180)
period = st.date_input("Period", value=(default_start, date.today()))

if len(period) != 2:
    st.info("Select a start and an end date.")
    st.stop()

df = repository.get_expenses(*period)

if df.empty:
    st.info("No expenses in this period. Add one from the sidebar.")
    st.stop()

# --- KPIs ---
days = max((period[1] - period[0]).days + 1, 1)
top_category = df.groupby("category")["amount"].sum().idxmax()

col_total, col_avg, col_top, col_count = st.columns(4)
col_total.metric("Total spent", f"{df['amount'].sum():,.2f}")
col_avg.metric("Daily average", f"{df['amount'].sum() / days:,.2f}")
col_top.metric("Top category", top_category)
col_count.metric("Transactions", len(df))

# --- Gráficos ---
left, right = st.columns(2)
with left:
    st.subheader("By category")
    st.plotly_chart(charts.category_breakdown(df), width="stretch")
with right:
    st.subheader("Monthly trend")
    st.plotly_chart(charts.monthly_trend(df), width="stretch")

st.subheader("Daily spending")
st.plotly_chart(charts.daily_spending(df), width="stretch")

# --- Detalle y borrado ---
st.subheader("Transactions")
st.dataframe(
    df.drop(columns="id").assign(spent_on=df["spent_on"].dt.date),
    width="stretch",
    hide_index=True,
)

with st.expander("Delete an expense"):
    labels = {
        row.id: f"{row.spent_on:%Y-%m-%d} · {row.category} · {row.amount:,.2f} · {row.description}"
        for row in df.itertuples()
    }
    selected = st.selectbox("Expense", list(labels), format_func=labels.get)
    if st.button("Delete"):
        repository.delete_expense(selected)
        st.rerun()
