import streamlit as st
import pandas as pd
import numpy as np
import time

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="E.J. Flores | Cloud Portfolio",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================================================
# SIDEBAR
# ======================================================
def render_sidebar():
    st.sidebar.image("https://api.dicebear.com/9.x/avataaars/svg?seed=EJ", width=100)
    st.sidebar.title("E.J. Gabriel Flores")
    st.sidebar.caption("4th Year BSIT • Aspiring Cloud Engineer")
    st.sidebar.markdown("---")

    return st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Projects", "Skills", "Terminal"]
    )

# ======================================================
# DASHBOARD PAGE
# ======================================================
def dashboard_page():
    st.title("☁️ Cloud Infrastructure Dashboard")
    st.markdown("### System Status: **ONLINE 🟢**")

    # Metrics Row
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Academic Year", "4th Year", "Graduating Soon")
    col2.metric("Projects Deployed", "7+", "2 Active")
    col3.metric("Current Focus", "Applied AI", "Capstone")
    col4.metric("Cloud Goal", "AWS/Azure", "Learning")

    st.divider()

    # Chart Section
    st.subheader("📊 Weekly Coding Activity (Simulated)")

    np.random.seed(42)  # Stable random look
    chart_data = pd.DataFrame(
        np.random.randn(20, 3).cumsum(axis=0),
        columns=["Python (Backend)", "React (Frontend)", "Cloud Config"]
    )

    st.line_chart(chart_data)

    # Notifications
    col_a, col_b = st.columns([2, 1])

    with col_a:
        st.info("ℹ️ Integrated AI SDD Evaluator into the main pipeline.")
        st.success("✅ Boarding House Finder mobile view is fully responsive.")

    with col_b:
        st.warning("⚠️ Pending: Capstone Documentation Review")

# ======================================================
# PROJECTS PAGE
# ======================================================
def projects_page():
    st.title("🚀 Project Deployments")

    with st.expander("📂 SDD Document Evaluator (Capstone)", expanded=True):
        st.markdown("**Role:** Lead Developer")
        st.markdown("**Tech Stack:** Python • Applied AI • NLP")
        st.write("AI-powered tool for automated evaluation of Software Design Documents.")
        st.progress(85)

    with st.expander("📂 Boarding House Finder"):
        st.markdown("**Role:** Mobile Frontend Developer")
        st.markdown("**Tech Stack:** React • CSS • Mobile-First Design")
        st.write("Responsive platform helping students locate accommodation in Cebu.")
        st.progress(100)

# ======================================================
# SKILLS PAGE
# ======================================================
def skills_page():
    st.title("⚡ Technical Stack")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Core Development")
        st.write("• Python (NumPy / Pandas)")
        st.write("• Java (Spring Boot)")
        st.write("• JavaScript (React)")

    with col2:
        st.subheader("Cloud & Tools")
        st.write("• Git / GitHub")
        st.write("• Linux / SSH")
        st.write("• Streamlit")

# ======================================================
# TERMINAL PAGE
# ======================================================
def terminal_page():
    st.title("💻 Live Terminal Simulation")
    st.caption("Simulated Shell Environment")

    if "history" not in st.session_state:
        st.session_state.history = []

    cmd = st.text_input("admin@ej-portfolio:~$", placeholder="Type 'help'")

    if cmd:
        response = ""

        if cmd.lower() == "help":
            response = """
Available Commands:
• whoami  : Display profile info
• contact : Show email address
• clear   : Clear terminal
"""
        elif cmd.lower() == "contact":
            response = "Email: ej.flores@cit.edu (Simulated)"
        elif cmd.lower() == "whoami":
            response = "User: E.J. Flores | Role: BSIT Student | Location: Cebu, PH"
        elif cmd.lower() == "clear":
            st.session_state.history = []
            return
        else:
            response = f"Command not found: {cmd}"

        st.session_state.history.append(f"$ {cmd}")
        st.session_state.history.append(response)

    # Display terminal history
    st.code("\n".join(st.session_state.history), language="bash")

# ======================================================
# MAIN ROUTER
# ======================================================
menu = render_sidebar()

if menu == "Dashboard":
    dashboard_page()
elif menu == "Projects":
    projects_page()
elif menu == "Skills":
    skills_page()
elif menu == "Terminal":
    terminal_page()
