import streamlit as st
import pandas as pd
import numpy as np
import time

st.title("📡 Live Network Monitoring Console")

st.warning("⚠ Simulated Real-Time Infrastructure Monitoring")

routers = ["Router-1", "Router-2", "Router-3", "Core-Switch"]

for device in routers:
    st.write(f"Checking {device} status...")
    time.sleep(0.8)
    st.success(f"{device} is ONLINE 🟢")

st.markdown("### 📊 Bandwidth Usage Simulation")

traffic_data = pd.DataFrame(
    np.random.randn(100, 1),
    columns=["Bandwidth Usage"]
)

st.area_chart(traffic_data)

cpu = np.random.randint(30, 90)
memory = np.random.randint(40, 95)

col1, col2 = st.columns(2)
col1.metric("Server CPU Usage", f"{cpu}%")
col2.metric("Memory Utilization", f"{memory}%")
