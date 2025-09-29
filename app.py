import streamlit as st 
import requests 
 
st.set_page_config(page_title="LangGraph Chatbot", page_icon="
 🤖
 ") 
 
st.title("
 🤖
 LangGraph Chatbot") 
 
if "chat_history" not in st.session_state: 
    st.session_state["chat_history"] = [] 
 
user_input = st.chat_input("Type your message...") 
 
if user_input: 
    st.session_state.chat_history.append(("You", user_input)) 
    # Send to FastAPI 
    response = requests.post("http://localhost:8000/chat", json={"text": user_input}) 
    bot_reply = response.json()["reply"] 
    st.session_state.chat_history.append(("Bot", bot_reply)) 
 
 
for sender, msg in st.session_state.chat_history: 
    if sender == "You": 
        st.markdown(f"**
 🧑
 {sender}:** {msg}") 
    else: 
        st.markdown(f"**
 🤖
 {sender}:** {msg}")