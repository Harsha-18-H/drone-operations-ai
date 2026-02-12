import streamlit as st
from agent import handle_query

st.set_page_config(page_title="Drone Operations Coordinator AI", layout="wide")

st.title("Drone Operations Coordinator AI")

st.write(
    "Ask me about pilot availability, drone inventory, assignments, conflicts, or urgent reassignments."
)

user_input = st.text_input("Enter your request:")

if user_input:
    result = handle_query(user_input)

    st.subheader("Response")

    if isinstance(result, str):
        st.write(result)
    else:
        st.dataframe(result)
