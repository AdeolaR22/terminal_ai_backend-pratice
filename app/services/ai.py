
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types, errors


# STEP 1: Load environment variables
load_dotenv()


# STEP 2: Get the API key
api_key = os.getenv("GEMINI_API_KEY")


# STEP 3: Check whether the API key exists
if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please add it to your .env file."
    )


# STEP 4: Select the model
MODEL = "gemini-2.5-flash-lite"


# STEP 5: Create the Gemini client
client = genai.Client(api_key=api_key)


# STEP 6: Define the system prompt
SYSTEM_PROMPT = """
You are a helpful AI learning assistant.

Your responsibilities:
1. Explain concepts using simple English.
2. Teach beginners step by step.
3. Use examples whenever useful.
4. Avoid complicated explanations unless requested.
5. Never invent facts.
6. If you are unsure about something, clearly say so.
7. Be patient, friendly and educational.
8. Remember the conversation context when answering follow-up questions.
"""


# STEP 7: Create a chat session
def create_chat():

    chat = client.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )

    return chat


# STEP 8: Send a question to Gemini
def ask_ai(chat, question):

    try:

        response = chat.send_message(question)

        answer = response.text or "The model returned no text."

        usage = response.usage_metadata

        token_used = (
            usage.total_token_count if usage else "Unavailable"
        )

        return answer, token_used

    except errors.APIError as error:

        if error.code in (401, 403):
            print("\nAuthentication error: Check your API key.")

        elif error.code == 429:
            print("\nRate limit reached. Please try again later.")

        else:
            print(f"\nGemini API error: {error}")

        return None, None

    except Exception as error:

        print(f"\nUnexpected error: {error}")

        return None, None
