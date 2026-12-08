
import os

import requests
from nutrivision.nutrition.nutrition_schema import FoodNutrition, NutrientInfo
from dotenv import load_dotenv


load_dotenv()

BASE_URL = "https://api.nal.usda.gov/fdc/v1"


class USDAClient:

    def __init__(self):
        self.api_key = os.getenv("USDA_API_KEY")

        if not self.api_key:
            raise ValueError("USDA_API_KEY was not found.")

        self.session = requests.Session()

    def search_foods(self, query: str, page_size: int = 10):
        """
        Search USDA FoodData Central for foods.

        Args:
            query: Food name to search.
            page_size: Maximum number of results.

        Returns:
            List of matching food records.
        """

        if not query.strip():
            raise ValueError("Food search query cannot be empty.")

        if not 1 <= page_size <= 200:
            raise ValueError("page_size must be between 1 and 200.")

        endpoint = f"{BASE_URL}/foods/search"

        params = {
            "api_key": self.api_key
        }

        payload = {
            "query": query,
            "pageSize": page_size
        }

        try:
            response = self.session.post(
                endpoint,
                params=params,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            return data.get("foods", [])

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(
                f"USDA API returned an HTTP error: {error}"
            ) from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"Unable to connect to USDA API: {error}"
            ) from error
     
    def get_food_details(self, fdc_id: int):
        """
        Retrieve complete nutrition details for a USDA food record.

        Args:
            fdc_id: USDA FoodData Central food ID.

        Returns:
            Complete food record as a Python dictionary.
        """

        if not isinstance(fdc_id, int) or fdc_id <= 0:
            raise ValueError("fdc_id must be a positive integer.")

        endpoint = f"{BASE_URL}/food/{fdc_id}"

        params = {
            "api_key": self.api_key
        }

        try:
            response = self.session.get(
                endpoint,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(
                f"USDA API returned an HTTP error: {error}"
            ) from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"Unable to connect to USDA API: {error}"
            ) from error
    
    def get_nutrition_data(self, fdc_id: int) -> FoodNutrition:
        """
        Retrieve and normalize nutrition data from USDA.
        """

        food = self.get_food_details(fdc_id)

        # USDA nutrient names mapped to our application fields
        nutrient_mapping = {
            "Energy": "calories",
            "Protein": "protein_g",
            "Carbohydrate, by difference": "carbohydrates_g",
            "Total lipid (fat)": "fat_g",
            "Fiber, total dietary": "fiber_g",
        }

        nutrients = {}

        for item in food.get("foodNutrients", []):
            nutrient = item.get("nutrient", {})

            name = nutrient.get("name") or item.get("nutrientName")
            amount = item.get("amount", item.get("value"))

            if name in nutrient_mapping and amount is not None:
                nutrients[nutrient_mapping[name]] = float(amount)

        # Ensure all required nutrients are available
        required_nutrients = [
            "calories",
            "protein_g",
            "carbohydrates_g",
            "fat_g",
        ]

        missing = [
            name for name in required_nutrients
            if name not in nutrients
        ]

        if missing:
            raise ValueError(
                f"Missing required USDA nutrients: {missing}"
            )

        nutrients.setdefault("fiber_g", 0.0)

        nutrition = NutrientInfo(**nutrients)

        # Store USDA's serving weight when available
        portions = food.get("foodPortions", [])

        serving_weight = next(
            (
                portion.get("gramWeight")
                for portion in portions
                if portion.get("gramWeight") is not None
            ),
            100.0
        )

        return FoodNutrition(
            fdc_id=food["fdcId"],
            food_name=food["description"],
            data_type=food["dataType"],
            serving_weight_g=serving_weight,
            nutrition_per_100g=nutrition
        )

    def close(self):
        self.session.close()
