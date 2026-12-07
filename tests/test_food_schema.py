
from pydantic import ValidationError

from nutrivision.vision.food_schema import FoodAnalysis


# Valid food analysis
valid_data = {
    "food_items": [
        {
            "name": "Vegetable biryani",
            "visible_ingredients": [
                "basmati rice",
                "potato",
                "carrot",
                "cauliflower"
            ],
            "uncertain_ingredients": [
                "green beans"
            ]
        }
    ],
    "observations": [
        "Rice contains visible spices",
        "Fried onions are visible on top"
    ]
}

# Validate the data
analysis = FoodAnalysis.model_validate(valid_data)

print("Validated food analysis:")
print(analysis.model_dump())


# Test invalid data
invalid_data = {
    "food_items": [
        {
            "name": 123,
            "visible_ingredients": "potato",
            "uncertain_ingredients": []
        }
    ],
    "observations": []
}

try:
    FoodAnalysis.model_validate(invalid_data)
except ValidationError as error:
    print("\nValidation failed as expected:")
    print(error)
