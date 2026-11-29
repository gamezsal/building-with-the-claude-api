from dotenv import load_dotenv
from anthropic import Anthropic

# Load API key from .env and initialize client
load_dotenv()
client = Anthropic()
model = "claude-haiku-4-5"


# Helper functions updated with stop_sequences
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages, system=None, temperature=1.0, stop_sequences=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences

    message = client.messages.create(**params)
    return message.content[0].text


# --- Test 1: Assistant message prefilling (eliminates conversational filler) ---
messages_prefill = []
add_user_message(messages_prefill, "Is coffee or tea more popular globally? Answer briefly.")
add_assistant_message(messages_prefill, "Globally,")

response_prefill = chat(messages_prefill, temperature=0.3)
print("=== TEST 1: ASSISTANT PREFILL ===")
# Recombine the prefill string with Claude's continuation
print("Globally," + response_prefill)


# --- Test 2: Stop sequences (halts immediately when delimiter is reached) ---
messages_stop = []
add_user_message(messages_stop, "List the top 10 programming languages, numbered 1 to 10.")

response_stop = chat(messages_stop, temperature=0.3, stop_sequences=["4."])
print("\n=== TEST 2: STOP SEQUENCE AT '4.' ===")
print(response_stop.strip())


# --- Test 3: Prefill + Stop Sequence for clean JSON ---
messages_json = []
add_user_message(
    messages_json,
    "Generate a JSON object with keys 'language', 'year_created', and 'creator' for Python."
)
add_assistant_message(messages_json, "{")

response_json = chat(messages_json, temperature=0.0, stop_sequences=["}"])
clean_json = "{" + response_json + "}"

print("\n=== TEST 3: PREFILL + STOP SEQUENCE (RAW JSON) ===")
print(clean_json)