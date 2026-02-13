import streamlit as st

st.title("👨‍💼 Professional Profile")

st.markdown("""
### Senior Network Engineer

Results-driven Network Engineer with 5+ years of experience 
in designing, implementing, and securing enterprise infrastructure.

Specializing in:

- Enterprise LAN/WAN Architecture
- Network Security & Firewalls
- Cloud Networking (AWS & Azure)
- Network Automation using Python
- Infrastructure Optimization
""")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🎯 Mission")
    st.write("""
    To design secure, scalable, and automated networks 
    that support modern enterprise environments.
    """)

with col2:
    st.subheader("💡 Philosophy")
    st.write("""
    Secure. Optimize. Automate. Scale.
    """)

with st.expander("Career Highlights"):
    st.write("✔ Designed 100+ enterprise networks")
    st.write("✔ Reduced downtime by 35%")
    st.write("✔ Led cloud migration projects")
