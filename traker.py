import datetime
import pandas as pd
import streamlit as st

# Page Configuration
st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="wide")
st.title("💰 Personal Expense Tracker")

# Initialize session state to store expenses while the app is open
if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame(
        columns=["Name", "Date", "Category", "Payment Method", "Amount"]
    )

# --- SIDEBAR: Budget Setup & Add Expense ---
with st.sidebar:
    st.header("1. Set Total Budget / Salary")
    salary = st.number_input(
        "Enter Total Salary / Budget (₹)", min_value=0.0, value=50000.0, step=500.0
    )

    st.divider()

    st.header("2. Add New Expense")
    with st.form("expense_form", clear_on_submit=True):
        exp_name = st.text_input("Expense Name (e.g., Groceries, Rent)")
        exp_date = st.date_input("Date of Expense", datetime.date.today())
        exp_category = st.selectbox(
            "Category",
            ["Food", "Transport", "Bills", "Shopping", "Entertainment", "Other"],
        )
        pay_method = st.selectbox(
            "Payment Method", ["UPI", "Cash", "Credit Card", "Debit Card", "Net Banking"]
        )
        exp_amount = st.number_input(
            "Expense Amount (₹)", min_value=0.0, step=50.0
        )

        submitted = st.form_submit_button("Add Expense")

        if submitted:
            if exp_name.strip() == "" or exp_amount <= 0:
                st.error("Please enter a valid expense name and amount.")
            else:
                new_row = pd.DataFrame(
                    {
                        "Name": [exp_name],
                        "Date": [exp_date],
                        "Category": [exp_category],
                        "Payment Method": [pay_method],
                        "Amount": [exp_amount],
                    }
                )
                st.session_state.expenses = pd.concat(
                    [st.session_state.expenses, new_row], ignore_index=True
                )
                st.success(f"Added '{exp_name}' successfully!")

# --- CALCULATIONS ---
total_expenses = st.session_state.expenses["Amount"].sum()
remaining_budget = salary - total_expenses

# --- DISCLAIMER / ALERTS ---
if salary > 0:
    if remaining_budget < 0:
        st.error(
            f"🚨 **OVER BUDGET DISCLAIMER:** You have exceeded your total budget by ₹{abs(remaining_budget):,.2f}!"
        )
    elif remaining_budget <= (0.20 * salary):
        st.warning(
            f"⚠️ **LOW BUDGET DISCLAIMER:** Your budget is almost complete! Only ₹{remaining_budget:,.2f} (20% or less) remaining."
        )

# --- DASHBOARD METRICS ---
st.subheader("📊 Dashboard Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Salary / Budget", f"₹{salary:,.2f}")
col2.metric("Total Expenses", f"₹{total_expenses:,.2f}")
col3.metric("Remaining Budget", f"₹{remaining_budget:,.2f}")

st.divider()

# --- EXPENSE HISTORY TABLE & DATA VISUALIZATION ---
col_table, col_chart = st.columns([1.3, 1])

with col_table:
    st.subheader("📋 Expense History")
    if not st.session_state.expenses.empty:
        st.dataframe(st.session_state.expenses, use_container_width=True)
    else:
        st.info("No expenses added yet. Use the sidebar to add your first expense.")

with col_chart:
    st.subheader("📈 Spending Breakdown")
    if not st.session_state.expenses.empty:
        chart_type = st.radio(
            "Group visualization by:", ["Category", "Payment Method"], horizontal=True
        )
        grouped_data = st.session_state.expenses.groupby(chart_type)["Amount"].sum()
        st.bar_chart(grouped_data)
    else:
        st.info("Add expenses to see visual charts here.")
