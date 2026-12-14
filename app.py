import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

# Page design
st.set_page_config(page_title="Funny Chatbot", page_icon="😂")
st.title("😂 Funny Chatbot")
st.caption("Ask me anything. I remember what you say!")

model = ChatGroq(model="openai/gpt-oss-20b", temperature=0.9)

# Change this text to change the bot's behaviour
SYSTEM_PROMPT = (
    "You are a funny chatbot. Reply with humour and jokes, "
    "but still answer the question correctly. Keep replies short."
)

# Memory: session_state keeps the chat history while the page is open
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=SYSTEM_PROMPT)]

# Sidebar
with st.sidebar:
    st.header("Options")
    if st.button("Clear chat"):
        st.session_state.messages = [SystemMessage(content=SYSTEM_PROMPT)]
        st.rerun()

# Show old messages
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)

# Input box at the bottom
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append(HumanMessage(content=user_input))
    st.chat_message("user").write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking of a joke..."):
            response = model.invoke(st.session_state.messages)
        st.write(response.content)

    st.session_state.messages.append(AIMessage(content=response.content))