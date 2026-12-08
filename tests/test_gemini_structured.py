
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from nutrivision.vision.food_schema import FoodAnalysis

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY was not found.")

# Initialize Gemini
client = genai.Client(api_key=api_key)

# Load food image
image_path = Path("data/sample_images/Vegetable-Dum-Biryani-5.jpg")

with open(image_path, "rb") as image_file:
    image_bytes = image_file.read()

image_part = types.Part.from_bytes(
    data=image_bytes,
    mime_type="image/jpeg"
)

# Instructions for Gemini
prompt = """
Analyze this food photograph.

Identify the visible food items and their ingredients.

Separate ingredients that are clearly visible from ingredients
that are uncertain.

Do not invent ingredients.
Do not estimate calories or food weight.

Return the analysis using the requested JSON structure.
"""

# Request structured JSON from Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[prompt, image_part],
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=FoodAnalysis
    )
)

# Validate Gemini's JSON using Pydantic
analysis = FoodAnalysis.model_validate_json(response.text)

print("\nStructured Gemini Food Analysis:")
print(analysis.model_dump_json(indent=2))
