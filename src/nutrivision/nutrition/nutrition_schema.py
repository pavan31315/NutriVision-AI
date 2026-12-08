
from pydantic import BaseModel, Field


class NutrientInfo(BaseModel):
    calories: float = Field(ge=0)
    protein_g: float = Field(ge=0)
    carbohydrates_g: float = Field(ge=0)
    fat_g: float = Field(ge=0)
    fiber_g: float = Field(default=0, ge=0)


class FoodNutrition(BaseModel):
    fdc_id: int
    food_name: str
    data_type: str

    serving_weight_g: float = Field(gt=0)

    nutrition_per_100g: NutrientInfo
