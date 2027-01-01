import unittest

from food import FOODS
from species import Species, DietType, SPECIES, can_eat


class TestSpecies(unittest.TestCase):

    def test_valid_species_creation(self):
        rabbit = Species(
            "rabbit",
            DietType.HERBIVORE,
            frozenset(["grass", "berries"]),
            2
        )

        self.assertEqual(rabbit.name, "rabbit")
        self.assertEqual(rabbit.diet_type, DietType.HERBIVORE)
        self.assertEqual(rabbit.edible_foods, frozenset(["grass", "berries"]))
        self.assertEqual(rabbit.default_metabolic_cost, 2)

    def test_unknown_food(self):
        with self.assertRaises(ValueError):
            Species(
                "rabbit",
                DietType.HERBIVORE,
                frozenset(["carrot"]),
                2
            )

    def test_empty_diet(self):
        with self.assertRaises(ValueError):
            Species(
                "rabbit",
                DietType.HERBIVORE,
                frozenset(),
                2
            )

    def test_invalid_metabolic_cost(self):
        for cost in [0, -1, -5]:
            with self.subTest(cost=cost):
                with self.assertRaises(ValueError):
                    Species(
                        "rabbit",
                        DietType.HERBIVORE,
                        frozenset(["grass"]),
                        cost
                    )

    def test_invalid_diet_category(self):
        with self.assertRaises(ValueError):
            Species(
                "rabbit",
                DietType.HERBIVORE,
                frozenset(["meat"]),
                2
            )

    def test_can_eat(self):
        self.assertTrue(can_eat(SPECIES["rabbit"], FOODS["grass"]))
        self.assertFalse(can_eat(SPECIES["rabbit"], FOODS["meat"]))

        self.assertTrue(can_eat(SPECIES["wolf"], FOODS["meat"]))
        self.assertFalse(can_eat(SPECIES["wolf"], FOODS["grass"]))

        self.assertTrue(can_eat(SPECIES["bear"], FOODS["berries"]))
        self.assertTrue(can_eat(SPECIES["bear"], FOODS["fish"]))