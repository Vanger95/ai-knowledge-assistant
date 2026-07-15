import streamlit as st

st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🤖",
    layout="wide",
)

st.sidebar.title("Navigation")

selected_page = st.sidebar.radio(
    "Choose a page",
    ["Home", "Upload Documents", "Chat"],
)

if selected_page == "Home":
    st.title("AI Knowledge Assistant")
    st.write(
        "Upload company documents and ask questions using an "
        "AI-powered knowledge assistant."
    )

    st.info(
        "This project is currently under development. "
        "Document upload and AI chat will be added in later sprints."
    )

elif selected_page == "Upload Documents":
    st.title("Upload Documents")
    st.write("The document upload feature will be implemented in a later sprint.")

elif selected_page == "Chat":
    st.title("Chat")
    st.write("The AI chat feature will be implemented in a later sprint.")