import unittest

from environment import generate_food_schedule

class TestEnvironement(unittest.TestCase):
    def test_generate_food_schedule_valid(self):
        steps = 10
        food_probability = 0.5
        seed = 42
        schedule = generate_food_schedule(steps, food_probability, seed)
        self.assertEqual(len(schedule), steps)
        self.assertTrue(all(isinstance(item, bool) for item in schedule))

    def test_generate_food_schedule_invalid_steps(self):
        with self.assertRaises(ValueError):
            generate_food_schedule(0, 0.5, 42)

    def test_generate_food_schedule_invalid_probability(self):
        with self.assertRaises(ValueError):
            generate_food_schedule(10, -0.1, 42)
        with self.assertRaises(ValueError):
            generate_food_schedule(10, 1.1, 42)