import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖"
)

st.title("🤖 AI Chat Assistant")
st.write("Welcome! Ask me anything.")

# API connection
api_key = st.secrets.get("GEMINI_API_KEY")

if not api_key:
    st.error("API key not configured.")
    st.stop()

client = genai.Client(api_key=api_key)

# Conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Ask your question here...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                history = []

                for msg in st.session_state.messages[:-1]:
                    history.append({
                        "role": "user" if msg["role"] == "user" else "model",
                        "parts": [{"text": msg["content"]}]
                    })

                chat = client.chats.create(
                    model="gemini-3.5-flash",
                    history=history
                )

                response = chat.send_message(user_input)

                answer = response.text

                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")
