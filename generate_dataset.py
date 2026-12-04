import json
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


def generate_dataset():
    """Generate AWS evaluation tasks with 'task' and 'format' ('python', 'json', or 'regex') fields."""
    prompt = """
Generate an evaluation dataset of 3 realistic AWS developer tasks covering a mix
of Python, JSON, and Regex solutions. Each task should be concise and
self-contained without needing external files.

Return ONLY a valid JSON array of objects, where each object has a "task" key
and a "format" key set to "python", "json", or "regex".
Example format:
[
  {
    "task": "Write a Python snippet using boto3 to list S3 bucket names.",
    "format": "python"
  }
]
""".strip()

    messages = []
    add_user_message(messages, prompt)
    # Prefill with ```json and stop at closing ``` so json.loads() parses cleanly
    add_assistant_message(messages, "```json")

    raw_response = chat(messages, temperature=0.7, stop_sequences=["```"])
    dataset = json.loads(raw_response)

    valid_formats = {"python", "json", "regex"}
    for item in dataset:
        if "task" not in item or item.get("format") not in valid_formats:
            raise ValueError(f"Invalid dataset entry: {item}")

    return dataset


# --- Generate and save dataset.json ---
dataset = generate_dataset()

with open("dataset.json", "w", encoding="utf-8") as f:
    json.dump(dataset, f, indent=2)

print(f"Saved {len(dataset)} tasks to dataset.json:\n")
print(json.dumps(dataset, indent=2))