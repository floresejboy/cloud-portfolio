import streamlit as st
import pandas as pd

st.title("🛠 Technical Skills")

skills = {
    "Technology": [
        "Cisco Routing & Switching",
        "Firewall Security (Fortinet)",
        "AWS Networking",
        "Network Automation (Python)",
        "Linux Server Administration",
        "Monitoring Tools (Zabbix / SolarWinds)"
    ],
    "Proficiency (%)": [95, 90, 85, 80, 85, 88]
}

df = pd.DataFrame(skills)

st.dataframe(df, use_container_width=True)

st.markdown("### Skill Performance Overview")
st.bar_chart(df.set_index("Technology"))

selected_skill = st.selectbox("Select a Skill", df["Technology"])

level = df[df["Technology"] == selected_skill]["Proficiency (%)"].values[0]

st.metric(label=f"{selected_skill} Proficiency", value=f"{level}%")
