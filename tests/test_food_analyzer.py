
from nutrivision.vision.food_analyzer import analyze_food_image


image_path = "data/sample_images/Vegetable-Dum-Biryani-5.jpg"

# Call our reusable function
result = analyze_food_image(image_path)

# Display the result
print("\nFood Analysis Result:")
print(result.model_dump_json(indent=2))

# Display identified food names
print("\nIdentified Food Items:")

for food in result.food_items:
    print(f"- {food.name}")
