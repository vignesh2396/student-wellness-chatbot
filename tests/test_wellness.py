from wellness import (
    DEFAULT_MOOD,
    MOOD_OPTIONS,
    SYSTEM_PROMPT_TEMPLATE,
    build_wellness_prompt,
    get_wellness_response,
)


class FakeClient:
    def __init__(self, response="  hello there  "):
        self.response = response
        self.calls = []

    def text_generation(self, prompt, max_new_tokens=None, temperature=None):
        self.calls.append(
            {
                "prompt": prompt,
                "max_new_tokens": max_new_tokens,
                "temperature": temperature,
            }
        )
        return self.response


def test_mood_options_include_default():
    assert DEFAULT_MOOD in MOOD_OPTIONS
    assert len(MOOD_OPTIONS) == 6


def test_build_wellness_prompt_contains_mood_message_and_structure():
    prompt = build_wellness_prompt("I feel anxious about exams", "😔 Sad")

    assert "<|system|>" in prompt
    assert "<|user|>" in prompt
    assert "<|assistant|>" in prompt
    assert "The student is currently feeling 😔 Sad." in prompt
    assert "I feel anxious about exams" in prompt
    # Key behavior: empathetic support and a follow-up question.
    assert "respond with empathy, motivation, and relaxation tips" in prompt
    assert "ask a gentle follow-up question" in prompt


def test_build_wellness_prompt_uses_system_template():
    mood = "😌 Calm"
    prompt = build_wellness_prompt("hello", mood)
    assert SYSTEM_PROMPT_TEMPLATE.format(mood=mood) in prompt


def test_get_wellness_response_calls_client_and_strips_output():
    client = FakeClient(response="  You are doing your best. How can I help?  ")

    result = get_wellness_response(
        "I am stressed", "😣 Upset", client, max_new_tokens=123, temperature=0.4
    )

    assert result == "You are doing your best. How can I help?"
    assert len(client.calls) == 1
    call = client.calls[0]
    assert call["max_new_tokens"] == 123
    assert call["temperature"] == 0.4
    assert "I am stressed" in call["prompt"]
    assert "The student is currently feeling 😣 Upset." in call["prompt"]
    assert call["prompt"].endswith("<|assistant|>")
