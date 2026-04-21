import streamlit as st
from emotion_engine import get_emotion

st.set_page_config(page_title="Student Care Bot", page_icon="🌱")

st.title("🌱 Student Emotion-Aware Assistant")
st.write("How are you feeling about your studies today?")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Type something..."):
    # 1. Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Analyze emotion
    emotion, score = get_emotion(prompt)
    
    # 3. Create a supportive response based on emotion
    if emotion == "sadness":
        response = f"I sense you're feeling a bit down. Remember, it's okay to take a break. Your mental health matters more than one grade. ❤️"
    elif emotion == "fear":
        response = f"It sounds like you're anxious. Let's break your tasks into small steps. You've got this! 🛡️"
    elif emotion == "anger":
        response = f"I can feel the frustration. Take a deep breath. Want to talk about what's bothering you? 😤"
    elif emotion == "joy":
        response = f"That's wonderful! I'm so happy things are going well for you. Keep that momentum! ✨"
    else:
        response = f"I'm here for you. Tell me more about that."

    # 4. Display assistant response
    with st.chat_message("assistant"):
        st.markdown(f"*(Detected Mood: {emotion})* \n{response}")
    st.session_state.messages.append({"role": "assistant", "content": response})