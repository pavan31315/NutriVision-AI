
from nutrivision.nutrition.usda_client import USDAClient
from nutrivision.nutrition.nutrition_calculator import (
    calculate_nutrition,
)


def main():
    client = USDAClient()

    try:
        # Retrieve validated USDA nutrition data
        food = client.get_nutrition_data(2708985)

        # Test different serving weights
        serving_weights = [100, 172, 250, 300]

        print(f"\nFood: {food.food_name}")
        print("\nNutrition by serving size:\n")

        for weight in serving_weights:
            result = calculate_nutrition(food, weight)

            print(f"Serving: {weight} g")
            print(f"Calories: {result.calories} kcal")
            print(f"Protein: {result.protein_g} g")
            print(f"Carbs: {result.carbohydrates_g} g")
            print(f"Fat: {result.fat_g} g")
            print(f"Fiber: {result.fiber_g} g")
            print("-" * 40)

    finally:
        client.close()


if __name__ == "__main__":
    main()
