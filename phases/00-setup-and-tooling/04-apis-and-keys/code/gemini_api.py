import os

from dotenv import load_dotenv
from google import genai


# Load variables from .env
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not set")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Use the model we already tested successfully
MODEL = "gemini-3.7-flash"

try:
    response = client.models.generate_content(
        model=MODEL,
        contents="Explain what an API is in one simple sentence."
    )

    print("Gemini response:")
    print(response.text)

except Exception as e:
    print("API request failed:")
    print(type(e).__name__)
    print(e)
