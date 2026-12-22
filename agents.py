
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3-flash")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env file")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt
        )
        return response.text

    except Exception as e:
        return f"Gemini Error: {e}"
