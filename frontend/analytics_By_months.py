import streamlit as st
from datetime import datetime
import requests
import pandas as pd
from unicodedata import category

API_URL = "http://localhost:8000"


def analytics_by_month_tab():
    data = requests.get(f"{API_URL}/analytics_by_months/")
    expenses = data.json()
    df = pd.DataFrame(expenses)
    st.title("Expense breakdown by Months")
    st.bar_chart(data=df.set_index("Month_Name")["Total_Amount"])
    df_display = df[["Month_Number","Month_Name", "Total_Amount"]].rename(columns={
        "Month_Number":"",
        "Month_Name": "Month Name",
        "Total_Amount": "Total Amount"
    })
    st.dataframe(df_display, hide_index=True)






