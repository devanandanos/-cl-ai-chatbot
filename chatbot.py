import streamlit as st

# --- Chatbot Logic ---
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hey there! 👋 How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a bunch of Python code, but I'm doing great! 😄"
    elif "your name" in user_input:
        return "I'm ChatBuddy, your friendly chatbot 🤖"
    elif "joke" in user_input:
        return "Why did the computer go to therapy? Because it had a hard drive! 😂"
    elif "bye" in user_input:
        return "Goodbye! Have an amazing day! 🌟"
    else:
        return "Hmm, I’m not sure how to respond to that yet. Try asking something else!"

# --- Streamlit Interface ---
st.set_page_config(page_title="ChatBuddy 🤖", page_icon="💬")

st.title("💬 ChatBuddy - Simple Python Chatbot")
st.write("Chat with me below:")

# Initialize session state for conversation memory
if "conversation" not in st.session_state:
    st.session_state.conversation = []

# User input
user_input = st.text_input("You:", key="input")

if user_input:
    response = chatbot_response(user_input)
    st.session_state.conversation.append(("You", user_input))
    st.session_state.conversation.append(("ChatBuddy", response))
    st.experimental_rerun()

# Display conversation
for speaker, text in st.session_state.conversation:
    if speaker == "You":
        st.markdown(f"**👤 {speaker}:** {text}")
    else:
        st.markdown(f"**🤖 {speaker}:** {text}")
