
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY was not found.")

# Initialize Gemini
client = genai.Client(api_key=api_key)

# Locate the food image
image_path = Path("data/sample_images/Vegetable-Dum-Biryani-5.jpg")

# Read the image as binary data
with open(image_path, "rb") as image_file:
    image_bytes = image_file.read()

# Create an image part for Gemini
image_part = types.Part.from_bytes(
    data=image_bytes,
    mime_type="image/jpeg"
)

# Ask Gemini to identify the visible food
prompt = """
Analyze this food photograph.

1. Identify the food items visible.
2. Describe their visible characteristics.
3. Mention any ingredients you can reasonably recognize.
4. If something is uncertain, clearly say so.

Do not estimate calories or nutrition yet.
Focus only on identifying the food.
"""

# Send both text and image to Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[prompt, image_part]
)

print("\nGemini Food Analysis:")
print(response.text)
