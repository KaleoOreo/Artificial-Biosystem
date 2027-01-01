from dataclasses import dataclass
from enum import Enum

from food import FOODS, FoodType, FoodCategory

class DietType(Enum):
    HERBIVORE = "herbivore"
    CARNIVORE = "carnivore"
    OMNIVORE = "omnivore"

DIET_CATEGORIES = {
    DietType.HERBIVORE: frozenset([FoodCategory.PLANT]),
    DietType.CARNIVORE: frozenset([FoodCategory.ANIMAL]),
    DietType.OMNIVORE: frozenset([
        FoodCategory.PLANT,
        FoodCategory.ANIMAL
    ])
}

@dataclass(frozen=True)
class Species:
    name: str
    diet_type: DietType
    edible_foods: frozenset[str] # Diet should be fixed which is why we make a frozen set
    default_metabolic_cost: int

    def __post_init__(self):
        if not self.edible_foods:
            raise ValueError("edible_foods cannot be None")
        if self.default_metabolic_cost is None or self.default_metabolic_cost <= 0:
            raise ValueError("default_metabolic_cost must be positive")
        for food_name in self.edible_foods:
            if food_name not in FOODS:
                raise ValueError(f"Unknown food: {food_name}")
            if FOODS[food_name].category not in DIET_CATEGORIES[self.diet_type]:
                raise ValueError(f"{self.name} cannot eat {food_name} ({FOODS[food_name].category})")

SPECIES = {
    "rabbit": Species(
        "rabbit",
        DietType.HERBIVORE,
        frozenset(["grass", "berries"]),
        2,
    ),

    "wolf": Species(
        "wolf",
        DietType.CARNIVORE,
        frozenset(["meat"]),
        5,
    ),

    "bear": Species(
        "bear",
        DietType.OMNIVORE,
        frozenset(["berries", "insects", "fish", "meat"]),
        7,
    ),
}


def can_eat(species: Species, food: FoodType) -> bool:
    return food.name in species.edible_foods
