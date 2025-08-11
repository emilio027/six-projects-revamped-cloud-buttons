import streamlit as st
import pandas as pd

st.set_page_config(page_title="Law Firm Dashboard", layout="wide")
st.title("AI Law Firm Automation Dashboard")
st.caption("Executive snapshot • Minimalist theme")

df = pd.DataFrame({
    "Attorney": ["A","B","C","A","B","C"],
    "Matter": ["M1","M2","M3","M4","M5","M6"],
    "Status": ["Open","Open","Closing","Open","Closing","Open"],
    "BillableHours": [12,8,6,14,3,9],
    "Revenue": [2400,1200,900,2600,600,1700],
    "DueInDays": [5,12,2,30,7,15],
})
k1,k2,k3,k4 = st.columns(4)
k1.metric("Active Matters", int((df['Status']!='Closed').sum()))
k2.metric("Billable Utilization", "82%", "+3% WoW")
k3.metric("Revenue (demo)", f"${int(df['Revenue'].sum()):,}")
k4.metric("Deadlines ≤7 days", int((df['DueInDays']<=7).sum()))
st.subheader("Matters")
st.dataframe(df, use_container_width=True)
