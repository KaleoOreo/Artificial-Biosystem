import random

food_rng_3 = random.Random(3)

def generate_food_schedule(steps, food_probability, seed):
    if steps <= 0:
        raise ValueError("Number of steps cannot be 0 or negative.")
    if not (0 <= food_probability <= 1):
        raise ValueError("Food probability must be between 0 and 1.")
    rng = random.Random(seed)
    food_schedule = []
    for _ in range(steps):
        food_schedule.append(rng.random() < food_probability)

    return food_schedule

