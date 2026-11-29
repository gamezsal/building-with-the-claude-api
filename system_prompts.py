from dotenv import load_dotenv
from anthropic import Anthropic

# Load API key from .env and initialize client
load_dotenv()
client = Anthropic()
model = "claude-haiku-4-5"


# Helper functions
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages, system=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text


# --- Test 1: Without a system prompt (default behavior) ---
messages_default = []
add_user_message(messages_default, "How do I solve 5x + 3 = 2?")
default_answer = chat(messages_default)

print("=== WITHOUT SYSTEM PROMPT ===")
print(default_answer)


# --- Test 2: With the math tutor system prompt ---
tutor_system_prompt = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""

messages_tutor = []
add_user_message(messages_tutor, "How do I solve 5x + 3 = 2?")
tutor_answer = chat(messages_tutor, system=tutor_system_prompt)

print("\n=== WITH MATH TUTOR SYSTEM PROMPT ===")
print(tutor_answer)