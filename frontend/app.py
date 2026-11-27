import streamlit as st
from add_update_UI import add_update_tab
from analytics_ui import analytics_tab
from analytics_By_months import analytics_by_month_tab
API_URL = "http://localhost:8000"

st.title("Expense Tracking System ")
tab1,tab2,tab3 =st.tabs(["Add/Update","Analytics by Category", "Analytics by Months"])

with tab1:
    add_update_tab()
with tab2:
    analytics_tab()
with tab3:
    analytics_by_month_tab()

