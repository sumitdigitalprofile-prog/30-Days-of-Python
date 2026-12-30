import streamlit as st
import sqlite3
import pandas as pd
from alerts import classify_risk
from reports import generate_csv

st.set_page_config(page_title="LogSentinel", layout="wide")
st.title("LogSentinel")
st.subheader("Security Monitoring Dashboard")
st.write("Monitor. Detect. Protect.")
conn = sqlite3.connect("data/logsentinel.db")
df = pd.read_sql_query("SELECT * FROM security_logs", conn)
conn.close()
st.subheader("Security Logs")
st.dataframe(df)
failed_logs = df[df["event_type"] == "LOGIN_FAILED"]
successful_logs = df[df["event_type"] == "LOGIN_SUCCESS"]
st.subheader("Security Overview")
col1, col2, col3 = st.columns(3)
col1.metric("Total Logs", len(df))
col2.metric("Failed Logins", len(failed_logs))
col3.metric("Successful Logins", len(successful_logs))
st.subheader("Login Activity")
st.bar_chart(df["event_type"].value_counts())
st.subheader("Threat Analysis")
risk_df = failed_logs.groupby("ip_address").size().reset_index(name="Failed Attempts")
risk_df["Risk Level"] = risk_df["Failed Attempts"].apply(classify_risk)
st.dataframe(risk_df)
st.subheader("Download Security Reports")
col1, col2 = st.columns(2)
with col1:
    st.download_button(label="Download Security Logs", data=generate_csv(df), file_name="security_logs.csv", mime="text/csv")
with col2:
    st.download_button(label="Download Threat Report", data=generate_csv(risk_df), file_name="threat_report.csv", mime="text/csv")
