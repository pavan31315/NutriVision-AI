
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from nutrivision.vision.food_schema import FoodAnalysis


# Load environment variables
load_dotenv()

# Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY was not found.")

client = genai.Client(api_key=api_key)


def analyze_food_image(image_path: str | Path) -> FoodAnalysis:
    """
    Analyze a food photograph using Gemini Vision.

    Args:
        image_path: Path to the food photograph.

    Returns:
        Validated FoodAnalysis object.
    """

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    # Read image bytes
    image_bytes = image_path.read_bytes()

    # Prepare image for Gemini
    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type="image/jpeg"
    )

    # Instructions for Gemini
    prompt = """
    Analyze this food photograph.

    Identify the visible food items and their ingredients.

    Separate clearly visible ingredients from uncertain ingredients.

    Do not invent ingredients.
    Do not estimate calories or food weight.

    Return the analysis using the requested JSON structure.
    """

    # Generate structured response
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[prompt, image_part],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=FoodAnalysis
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    # Validate and return structured data
    analysis = FoodAnalysis.model_validate_json(
        response.text
    )

    return analysis
