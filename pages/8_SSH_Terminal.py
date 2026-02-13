import streamlit as st
import time

st.title("🖥 Remote SSH Console")

st.warning("Simulated Terminal Interface")

if "terminal_output" not in st.session_state:
    st.session_state.terminal_output = ""

command = st.text_input("Enter Command")

if st.button("Execute"):
    st.session_state.terminal_output += f"\n$ {command}"

    time.sleep(0.5)

    if command.lower() == "show ip route":
        st.session_state.terminal_output += "\nRouting Table: OSPF configured"
    elif command.lower() == "show interfaces":
        st.session_state.terminal_output += "\nGig0/1 - UP\nGig0/2 - UP"
    elif command.lower() == "exit":
        st.session_state.terminal_output += "\nConnection Closed."
    else:
        st.session_state.terminal_output += "\nCommand not recognized."

st.code(st.session_state.terminal_output, language="bash")
