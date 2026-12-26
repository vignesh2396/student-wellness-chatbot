"""Core wellness chatbot logic.

This module contains the testable, UI-independent logic used by the Streamlit app.
"""

MOOD_OPTIONS = ["≡ƒÖé Normal", "≡ƒÿó Sad", "≡ƒÿá Angry", "≡ƒÿî Calm", "≡ƒÿò Upset", "≡ƒÿÄ Cool"]

DEFAULT_MOOD = "≡ƒÖé Normal"

SYSTEM_PROMPT_TEMPLATE = (
    "You are a compassionate mental wellness chatbot for students. "
    "The student is currently feeling {mood}. "
    "Detect emotional tone and respond with empathy, motivation, and relaxation tips. "
    "After your response, ask a gentle follow-up question to encourage reflection or continued sharing."
)


def build_wellness_prompt(user_message, mood):
    """Build the full prompt sent to the language model."""
    system_prompt = SYSTEM_PROMPT_TEMPLATE.format(mood=mood)
    return f"<|system|>\n{system_prompt}\n<|user|>\n{user_message}\n<|assistant|>"


def get_wellness_response(user_message, mood, client, *, max_new_tokens=300, temperature=0.7):
    """Generate a wellness response using the provided Hugging Face client."""
    full_prompt = build_wellness_prompt(user_message, mood)
    response = client.text_generation(
        full_prompt, max_new_tokens=max_new_tokens, temperature=temperature
    )
    return response.strip()
