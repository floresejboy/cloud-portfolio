import streamlit as st

st.title("🚀 Major Network Deployments")

tab1, tab2, tab3 = st.tabs([
    "Enterprise LAN Deployment",
    "Cloud Migration",
    "Security Hardening"
])

with tab1:
    st.subheader("Enterprise LAN Infrastructure")
    st.write("""
    Designed and deployed multi-floor LAN architecture 
    with VLAN segmentation, redundancy (HSRP), and 
    centralized monitoring.
    """)
    st.progress(100)

with tab2:
    st.subheader("Hybrid Cloud Migration")
    st.write("""
    Migrated on-prem servers to AWS VPC environment 
    with secure IPSec VPN tunnels and subnet isolation.
    """)
    st.progress(100)

with tab3:
    st.subheader("Advanced Security Hardening")
    st.write("""
    Implemented firewall policies, IDS/IPS, 
    DDoS mitigation, and secure access control lists.
    """)
    st.progress(100)
