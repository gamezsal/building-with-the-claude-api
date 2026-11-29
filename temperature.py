from dotenv import load_dotenv
from anthropic import Anthropic

# Load API key from .env and initialize client
load_dotenv()
client = Anthropic()
model = "claude-haiku-4-5"


# Helper functions updated with temperature parameter
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages, system=None, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
    }
    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text


prompt = "Generate a one-sentence movie idea about a detective who can talk to houseplants."

# --- Test 1: Low temperature (0.0) - Deterministic / repeatable ---
print("=== TEMPERATURE 0.0 (3 RUNS) ===")
for i in range(1, 4):
    messages = []
    add_user_message(messages, prompt)
    response = chat(messages, temperature=0.0)
    print(f"Run {i}: {response}\n")

# --- Test 2: High temperature (1.0) - Creative / varied ---
print("=== TEMPERATURE 1.0 (3 RUNS) ===")
for i in range(1, 4):
    messages = []
    add_user_message(messages, prompt)
    response = chat(messages, temperature=1.0)
    print(f"Run {i}: {response}\n")