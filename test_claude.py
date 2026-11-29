from dotenv import load_dotenv
from anthropic import Anthropic

# 1. Load your ANTHROPIC_API_KEY from .env
load_dotenv()

# 2. Initialize the client and set the course model
client = Anthropic()
model = "claude-haiku-4-5"

# 3. Make your first request
message = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentence"
        }
    ]
)

# 4. Print the text response (required in a .py script to see output)
print(message.content[0].text)