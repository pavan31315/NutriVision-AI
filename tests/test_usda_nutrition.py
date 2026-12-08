
from nutrivision.nutrition.usda_client import USDAClient


def main():
    client = USDAClient()

    try:
        # Retrieve normalized nutrition data
        nutrition = client.get_nutrition_data(2708985)

        print("\nValidated USDA Nutrition Data:")
        print(nutrition.model_dump_json(indent=2))

        print("\nKey Nutrition Values:")
        print("Food:", nutrition.food_name)
        print("Calories:", nutrition.nutrition_per_100g.calories)
        print("Protein:", nutrition.nutrition_per_100g.protein_g, "g")
        print("Carbs:", nutrition.nutrition_per_100g.carbohydrates_g, "g")
        print("Fat:", nutrition.nutrition_per_100g.fat_g, "g")
        print("Fiber:", nutrition.nutrition_per_100g.fiber_g, "g")

    finally:
        client.close()


if __name__ == "__main__":
    main()
