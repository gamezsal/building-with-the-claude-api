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


def chat_stream(messages, system=None, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
    }
    if system:
        params["system"] = system

    with client.messages.stream(**params) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
        print()  # Add a newline after the stream finishes
        final_message = stream.get_final_message()

    return final_message


# --- Turn 1: Stream initial response and capture final_message ---
messages = []
add_user_message(messages, "Give me a 3-bullet summary of how HTTP streaming works.")

print("=== TURN 1 (STREAMING) ===")
final_message_1 = chat_stream(messages, temperature=0.3)

# Extract the full text from final_message to store in multi-turn history
turn_1_text = final_message_1.content[0].text
add_assistant_message(messages, turn_1_text)

print(f"\n[Turn 1 Metadata -> Stop reason: {final_message_1.stop_reason}, Output tokens: {final_message_1.usage.output_tokens}]")


# --- Turn 2: Follow-up using the captured Turn 1 history ---
add_user_message(messages, "Now summarize that first bullet in 10 words or fewer.")

print("\n=== TURN 2 (STREAMING FOLLOW-UP) ===")
final_message_2 = chat_stream(messages, temperature=0.3)
add_assistant_message(messages, final_message_2.content[0].text)