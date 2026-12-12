from fastapi import FastAPI
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors


app = FastAPI(
    title="Fast Api",
    description="Testing Api for my Ai development",
    version="1.0.0"
)



# 1. Load environment variables
load_dotenv()

# 2. Get the API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please add it to your .env file."
    )


# 3. Create the Gemini client
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-2.5-flash"


# 4. Give the assistant its instructions
SYSTEM_PROMPT = """
You are a helpful AI learning assistant.

Your responsibilities:
1. Explain difficult concepts in simple English.
2. Teach beginners step by step.
3. Use examples when helpful.
4. Avoid inventing facts.
5. If you are unsure, say so clearly.
6. Remember the conversation context when answering follow-up questions.
"""


# 5. Create a new chat session
def create_chat():
    return client.chats.create(
        model=MODEL_NAME,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )


# 6. Send a message and get the answer
def ask_gemini(chat, question):
    response = chat.send_message(question)

    answer = response.text or "I could not generate a text response."

    usage = response.usage_metadata

    if usage:
        token_usage = usage.total_token_count
    else:
        token_usage = "Not available"

    return answer, token_usage


# 7. Main application
def main():

    print("=" * 50)
    print("WELCOME TO YOUR TERMINAL AI ASSISTANT")
    print("=" * 50)

    print("Ask me anything.")
    print("Type 'exit' or 'quit' to stop.")
    print("Type '/new' to start a fresh conversation.\n")

    # Create the first chat session
    chat = create_chat()

    while True:

        question = input("You: ").strip()

        # Exit the application
        if question.lower() in ["exit", "quit"]:
            print("Assistant: Goodbye! Keep learning.")
            break

        # Start a new conversation
        if question.lower() == "/new":
            chat = create_chat()
            print("Assistant: A new conversation has started.\n")
            continue

        # Check for an empty question
        if not question:
            print("Assistant: Please enter a question.\n")
            continue

        try:

            answer, token_usage = ask_gemini(chat, question)

            print("\nAssistant:", answer)
            print("Model:", MODEL_NAME)
            print("Tokens used:", token_usage)
            print()

        except errors.APIError as error:

            if error.code in [401, 403]:
                print("Authentication error: Check your API key.\n")

            elif error.code == 429:
                print("Rate limit reached. Please wait and try again.\n")

            else:
                print(f"Gemini API error: {error.message}\n")

        except Exception as error:
            print(f"Unexpected error: {error}\n")


if __name__ == "__main__":
    main()
