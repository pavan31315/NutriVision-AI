
from nutrivision.nutrition.nutrition_schema import (
    FoodNutrition,
    NutrientInfo,
)


def calculate_nutrition(
    food: FoodNutrition,
    weight_g: float
) -> NutrientInfo:
    """
    Calculate nutrition for a given food weight.

    USDA nutrient values are stored per 100 grams.
    """

    if weight_g <= 0:
        raise ValueError("Food weight must be greater than zero.")

    # Calculate scaling factor
    factor = weight_g / 100

    # Scale each nutrient
    base = food.nutrition_per_100g

    return NutrientInfo(
        calories=round(base.calories * factor, 2),
        protein_g=round(base.protein_g * factor, 2),
        carbohydrates_g=round(base.carbohydrates_g * factor, 2),
        fat_g=round(base.fat_g * factor, 2),
        fiber_g=round(base.fiber_g * factor, 2),
    )
