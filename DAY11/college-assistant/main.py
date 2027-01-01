
import streamlit as st

from app.rag_chain import rag_chain


# Page configuration
st.set_page_config(
    page_title="SVEC College Assistant",
    page_icon="🎓",
    layout="centered"
)


# Application title
st.title("🎓 Sri Vasavi Engineering College")
st.subheader("College Information Assistant")

st.write(
    "Ask questions about departments, admissions, "
    "fees, examinations and college facilities."
)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# User input
user_question = st.chat_input("Ask your college-related question...")


if user_question:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_question}
    )

    with st.chat_message("user"):
        st.write(user_question)

    # Generate answer
    with st.chat_message("assistant"):

        with st.spinner("Finding information..."):

            try:
                response = rag_chain.invoke(user_question)

                st.write(response)

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

            except Exception as e:
                st.error(f"Error: {e}")
