import streamlit as st

st.title("📬 Contact & Project Inquiry")

with st.form("contact_form"):
    name = st.text_input("Full Name")
    company = st.text_input("Company Name")
    email = st.text_input("Email Address")
    project_type = st.selectbox(
        "Project Type",
        ["Enterprise Network Setup", "Cloud Migration", "Security Audit", "Consultation"]
    )
    message = st.text_area("Project Details")

    submit = st.form_submit_button("Submit Inquiry")

    if submit:
        st.success("Inquiry Submitted Successfully. Response within 24 hours.")

st.markdown("---")

st.subheader("Office Information")
st.write("📍 Philippines")
st.write("📧 ej.network@example.com")
st.write("🌐 Available for international remote projects")
