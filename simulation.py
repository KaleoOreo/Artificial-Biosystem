import random

def next_step(energy, age, metabolic_cost, food_available):
    if food_available == False:
        energy = energy - metabolic_cost

    if food_available == True:
        energy_gain = random.randint(10, 50)
        energy = energy + energy_gain - metabolic_cost

    age = age + 1 

    return (energy, age, metabolic_cost)


