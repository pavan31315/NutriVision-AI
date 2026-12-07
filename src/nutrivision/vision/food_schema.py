
from pydantic import BaseModel, Field


class FoodItem(BaseModel):
    name: str = Field(description="Name of the identified food")
    visible_ingredients: list[str] = Field(
        description="Ingredients that are visibly identifiable"
    )
    uncertain_ingredients: list[str] = Field(
        description="Ingredients that may be present but cannot be confirmed"
    )


class FoodAnalysis(BaseModel):
    food_items: list[FoodItem]
    observations: list[str] = Field(
        description="Additional observations about the food image"
    )
