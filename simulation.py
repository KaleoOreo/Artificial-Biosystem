def next_step(energy, age, metabolic_cost, food_available):
    energy -= metabolic_cost

    if food_available:
        energy += 3

    age += 1

    return energy, age, metabolic_cost