import requests
import streamlit as st

url = "http://localhost:11434/api/chat"


st.set_page_config(page_title ="Prashanth Chatbot")
st.title("**Welcome to Prashanth Chatbot**")

user_input = st.chat_input("Enter your message here...")

if user_input:
    st.chat_message("user").markdown(f"**You**: {user_input}")

    payload = {
        "model": "gemma3:1b",
        "messages": [
               {"role": "system", "content": "you are helpful assistant,give precise and accurate answers"},
               {"role": "user", "content": user_input}
     ],
       "stream": False
    }

    try:
        with st.spinner("Thinking..."):
            response = requests.post(url,json=payload)
            msg = response.json()["message"]["content"]
           
    except Exception as e:
        msg = f"Error: {e}"
    st.chat_message("assistant").markdown(f"**gemma**: {msg}")