import streamlit as st
from huggingface_hub import InferenceClient

from wellness import DEFAULT_MOOD, MOOD_OPTIONS, get_wellness_response

# Hugging Face token (securely stored in Streamlit secrets)
HF_TOKEN = st.secrets["HF_TOKEN"]
client = InferenceClient("meta-llama/Meta-Llama-3-8B", token=HF_TOKEN)

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "journal_entries" not in st.session_state:
    st.session_state.journal_entries = []
if "mood" not in st.session_state:
    st.session_state.mood = DEFAULT_MOOD

# Sidebar: Emoji Mood Tracker
st.sidebar.header("≡ƒºá Mood Tracker")
mood = st.sidebar.radio("How are you feeling today?", MOOD_OPTIONS)
st.session_state.mood = mood
st.sidebar.write(f"Selected mood: {mood}")

# Tabs for Chat and Journaling
tab1, tab2 = st.tabs(["≡ƒÆ¼ Chat", "≡ƒô¥ Journal"])

# ≡ƒÆ¼ Chat Tab
with tab1:
    st.title("≡ƒî▒ Student Wellness Chatbot")
    st.markdown("Type how you're feeling. I'm here to support you with empathy and encouragement.")

    user_input = st.text_area("≡ƒºæ What's on your mind?", placeholder="e.g., 'I feel anxious about exams'")

    if st.button("Send", key="chat_send"):
        if user_input:
            with st.spinner("Thinking with empathy..."):
                bot_response = get_wellness_response(user_input, st.session_state.mood, client)
                st.session_state.chat_history.append(("You", user_input))
                st.session_state.chat_history.append(("Bot", bot_response))

    # Display chat history
    for sender, message in st.session_state.chat_history:
        st.markdown(f"**{sender}:** {message}")

# ≡ƒô¥ Journal Tab
with tab2:
    st.title("≡ƒô¥ Personal Journal")
    st.markdown("Write freely about your thoughts. This is just for you.")

    journal_input = st.text_area("Today's reflection", placeholder="Write anything you want to reflect on...")

    if st.button("Save Entry", key="journal_save"):
        if journal_input:
            st.session_state.journal_entries.append(journal_input)
            st.success("Journal entry saved!")

    if st.session_state.journal_entries:
        st.markdown("### ≡ƒôÜ Your Entries")
        for i, entry in enumerate(st.session_state.journal_entries, 1):
            st.markdown(f"**Entry {i}:** {entry}")
