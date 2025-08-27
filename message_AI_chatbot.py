import streamlit as st
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Gemini with LangChain
model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

# Streamlit page config
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖", layout="wide")

# 🎨 Custom CSS for attractive but readable UI
st.markdown("""
    <style>
    /* Background gradient */
    .stApp {
        background: linear-gradient(135deg, #2c3e50, #3498db);
        color: black;
    }

    /* User message bubble */
    .stChatMessage.user {
        background-color: RGB(39, 186, 42) !important;
        color: #000000 !important;
        border-radius: 12px;
        padding: 10px;
        margin: 5px 0;
        border-left: 5px solid #1e90ff;
    }

    /* AI message bubble */
    .stChatMessage.assistant {
        background-color: #ffffff !important;
        color: #000000 !important;
        border-radius: 12px;
        padding: 10px;
        margin: 5px 0;
        border-left: 5px solid #ff9800;
    }

    h1 {
        color: #ffffff;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1>🤖 Gemini AI Chatbot</h1>", unsafe_allow_html=True)

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [SystemMessage(content="You are a helpful AI assistant.")]

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.chat_history.append(HumanMessage(content=user_input))
    response = model.invoke(st.session_state.chat_history)
    st.session_state.chat_history.append(AIMessage(content=response.content))

# Display messages clearly
for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(f"👤 **ANSAR:** {msg.content}")
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(f"🤖 **Gemini:** {msg.content}")
