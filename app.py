import streamlit as st
from chatbot import ask_model
st.title("Qwen")
st.write("Ask me Anything. ")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Type a message...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Qwen is thinking..."):
            answer = ask_model(st.session_state.messages)
        st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )