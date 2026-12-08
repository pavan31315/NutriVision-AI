
from nutrivision.nutrition.usda_client import USDAClient


def main():
    client = USDAClient()

    try:
        # Retrieve the USDA food record
        food = client.get_food_details(2708985)

        print("\nFood Details")
        print("Description:", food.get("description"))
        print("Data Type:", food.get("dataType"))
        
        print("\nAvailable Serving Sizes:\n")
        for portion in food.get("foodPortions", []):
            print("Description:", portion.get("portionDescription"))
            print("Weight (grams):", portion.get("gramWeight"))
            print("Amount:", portion.get("amount"))
            print("-" * 40)

        print("\nNutrition Information:\n")

        for item in food.get("foodNutrients", []):
            nutrient = item.get("nutrient", {})

            name = nutrient.get("name") or item.get("nutrientName")
            amount = item.get("amount", item.get("value"))
            unit = nutrient.get("unitName") or item.get("unitName")

            if name and amount is not None:
                print(f"{name}: {amount} {unit or ''}")

    finally:
        client.close()


if __name__ == "__main__":
    main()
