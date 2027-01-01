from dataclasses import dataclass
from enum import Enum

class FoodCategory(Enum):
    PLANT = "plant"
    ANIMAL = "animal"

    #An Enum lets us represent categories cleanly
    #For example, FoodCategory.PLANT.value will return "plant"

@dataclass(frozen=True) #Frozen because we don't want/need to ever change this structure.
class FoodType:
    name: str
    category: FoodCategory
    energy_per_unit: int

FOODS = {
    "grass": FoodType("grass", FoodCategory.PLANT, 2),
    "berries": FoodType("berries", FoodCategory.PLANT, 5),
    "insects": FoodType("insects", FoodCategory.ANIMAL, 8),
    "fish": FoodType("fish", FoodCategory.ANIMAL, 12),
    "meat": FoodType("meat", FoodCategory.ANIMAL, 10),
}
#A dict because we can access values by key
#For instance, FOODS["grass"] will return the respective FoodType object

