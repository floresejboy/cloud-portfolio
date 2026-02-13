import streamlit as st
import pandas as pd
import numpy as np

st.title("📊 Network Performance Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Years Experience", "5+")
col2.metric("Networks Deployed", "120+")
col3.metric("Uptime Average", "99.98%")
col4.metric("Certifications", "6")

st.markdown("---")

traffic = pd.DataFrame(
    np.random.randn(50, 3),
    columns=["Router Traffic", "Firewall Load", "Server Latency"]
)

st.line_chart(traffic)
