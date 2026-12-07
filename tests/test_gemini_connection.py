import os

from dotenv import load_dotenv
from google import genai

# Load the API key from the .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY was not found.")

# Initialize the Gemini client
client = genai.Client(api_key=api_key)

# Send our first request
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what a calorie is in one simple sentence."
)

print("Gemini response:")
print(response.text)
