
from nutrivision.nutrition.usda_client import USDAClient


def main():
    client = USDAClient()

    try:
        # Search USDA for vegetable biryani
        results = client.search_foods(
            query="vegetable biryani",
            page_size=10
        )

        print(f"\nTotal results returned: {len(results)}")

        print("\nUSDA Food Search Results:\n")

        for index, food in enumerate(results, start=1):
            print(f"Result {index}")
            print(f"Food ID: {food.get('fdcId')}")
            print(f"Description: {food.get('description')}")
            print(f"Data Type: {food.get('dataType')}")
            print("-" * 50)

    finally:
        client.close()


if __name__ == "__main__":
    main()
