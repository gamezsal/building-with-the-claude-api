from dotenv import load_dotenv
from anthropic import Anthropic

# Load API key from .env and initialize client
load_dotenv()
client = Anthropic()
model = "claude-haiku-4-5"


# Helper functions from Lesson 4
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )
    return message.content[0].text


# Start with an empty message list
messages = []

# Turn 1: Initial user question
add_user_message(messages, "Define quantum computing in one sentence")
answer = chat(messages)
print("Turn 1:", answer)

# Record Claude's reply, then ask a context-dependent follow-up
add_assistant_message(messages, answer)
add_user_message(messages, "Write another sentence")
final_answer = chat(messages)
print("\nTurn 2:", final_answer)