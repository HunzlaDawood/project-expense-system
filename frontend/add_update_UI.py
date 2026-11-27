import requests
import streamlit as st
from datetime import datetime

API_URL = "http://localhost:8000"


def add_update_tab():
    selected_date = st.date_input(
        "Enter date",
        datetime(2024, 8, 1),
        label_visibility="collapsed",
    )

    response = requests.get(f"{API_URL}/expenses/{selected_date}")
    if response.status_code == 200:
        existing_expenses = response.json()
    else:
        st.error("Failed to retrieve expenses")
        existing_expenses = []

    categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

    with st.form(key="expenses_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.subheader("Amount")
        with col2:
            st.subheader("Category")
        with col3:
            st.subheader("Notes")

        expenses = []
        for i in range(5):
            if i < len(existing_expenses):
                amount = float(existing_expenses[i].get("amount", 0.0))
                category = existing_expenses[i].get("category", "Shopping")
                notes = existing_expenses[i].get("notes", "")
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            category_index = categories.index(category) if category in categories else 0

            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input(
                    label="Amount",
                    min_value=0.0,
                    step=1.0,
                    value=amount,
                    key=f"amount_{selected_date}_{i}",
                    label_visibility="collapsed",
                )
            with col2:
                category_input = st.selectbox(
                    label="Category",
                    options=categories,
                    index=category_index,
                    key=f"category_{selected_date}_{i}",
                    label_visibility="collapsed",
                )
            with col3:
                notes_input = st.text_input(
                    label="Notes",
                    key=f"notes_{selected_date}_{i}",
                    value=notes,
                    label_visibility="collapsed",
                )

            expenses.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input,
            })

        submit_button = st.form_submit_button()
        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense["amount"] > 0]
            post_response = requests.post(
                f"{API_URL}/expenses/{selected_date}",
                json=filtered_expenses,
            )
            if post_response.status_code == 200:
                st.success("Expenses updated successfully")
            else:
                st.error("Failed to update expenses")