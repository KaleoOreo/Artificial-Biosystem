import unittest
from dataclasses import FrozenInstanceError

from food import FoodCategory, FoodType, FOODS


class TestFood(unittest.TestCase):

    def test_food_creation(self):
        food = FoodType("grass", FoodCategory.PLANT, 2)

        self.assertEqual(food.name, "grass")
        self.assertEqual(food.category, FoodCategory.PLANT)
        self.assertEqual(food.energy_per_unit, 2)

    def test_food_immutability(self):
        food = FoodType("grass", FoodCategory.PLANT, 2)

        with self.assertRaises(FrozenInstanceError):
            food.energy_per_unit = 10  # pyright: ignore[reportAttributeAccessIssue]