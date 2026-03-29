# 1. Load API key from .env
from anyio import Path
from dotenv import load_dotenv
import os
from google import genai

# Explicitly point to .env in parent folder
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)
api_key = os.getenv("GEMINI_API_KEY")  # Gets key from environment

# 2. Initialize client (no key hardcoded)
client = genai.Client(api_key=api_key)

# 3. Start chat session - maintains history automatically
chat = client.chats.create(model="gemini-3-flash-preview")

while True:
    user_input = input("User: ")
    if user_input.lower() in ['exit', 'quit']:
        print("Exiting the chatbot. Goodbye!")
        break
    # 4. Send message - appends to internal history
    response = chat.send_message(user_input)
    print(response.text)

    # 6. View full history (optional)
    print(chat.get_history())  # Shows all messages exchanged
