# 🌱 Student Wellness Chatbot

A compassionate AI-powered mental wellness chatbot designed specifically for students. This application provides emotional support, motivation, and relaxation tips through an empathetic conversational interface powered by Meta's LLaMA 3 model.

## ✨ Features

### 💬 Intelligent Chat Interface
- **AI-Powered Conversations**: Utilizes Meta-Llama-3-8B model for empathetic and contextual responses
- **Emotion Detection**: Responds with appropriate empathy based on detected emotional tone
- **Follow-up Questions**: Encourages reflection and continued sharing through gentle prompts
- **Chat History**: Maintains conversation context throughout the session

### 🧠 Mood Tracker
- **Emoji-Based Mood Selection**: Choose from 6 different mood states:
  - 🙂 Normal
  - 😢 Sad
  - 😠 Angry
  - 😌 Calm
  - 😕 Upset
  - 😎 Cool
- **Mood-Aware Responses**: The chatbot adapts its responses based on your current emotional state

### 📝 Personal Journal
- **Private Reflection Space**: Write freely about your thoughts and feelings
- **Entry Management**: Save and review all your journal entries
- **Persistent Storage**: Entries are maintained throughout your session

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Hugging Face account and API token
- Streamlit

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/student-wellness-chatbot.git
cd student-wellness-chatbot
```

2. Install required dependencies:
```bash
pip install streamlit huggingface-hub
```

3. Set up your Hugging Face token:
   - Create a `.streamlit/secrets.toml` file in the project directory
   - Add your Hugging Face token:
   ```toml
   HF_TOKEN = "your_huggingface_token_here"
   ```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 🛠️ Technology Stack

- **Frontend Framework**: Streamlit
- **AI Model**: Meta-Llama-3-8B (via Hugging Face Inference API)
- **Language**: Python 3
- **API Integration**: Hugging Face Hub

## 📖 Usage

### Using the Chat Feature

1. Select your current mood from the sidebar mood tracker
2. Navigate to the "💬 Chat" tab
3. Type your thoughts or concerns in the text area
4. Click "Send" to receive an empathetic response
5. Continue the conversation as needed

### Using the Journal Feature

1. Navigate to the "📝 Journal" tab
2. Write your thoughts in the reflection text area
3. Click "Save Entry" to store your journal entry
4. View all your saved entries below the input area

## 🔒 Privacy & Security

- **Secure Token Storage**: Hugging Face API tokens are stored securely using Streamlit secrets
- **Session-Based Data**: Chat history and journal entries are stored in session state and are not persisted to disk
- **Private Journaling**: Journal entries are only visible to you during your session

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Meta AI for the LLaMA 3 model
- Hugging Face for providing the inference API
- Streamlit for the intuitive web framework

## 📧 Support

If you encounter any issues or have questions, please open an issue on the GitHub repository.

---

**Note**: This chatbot is designed to provide emotional support and encouragement but is not a replacement for professional mental health services. If you're experiencing a mental health crisis, please contact a qualified mental health professional or crisis helpline.