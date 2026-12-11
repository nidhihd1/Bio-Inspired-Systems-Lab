# Supplementary notebook example: Production Cost Optimization
# This is kept separate from Experiment 7 because the BIS syllabus specifies
# Gene Expression Algorithm for Experiment 7.

import random


def cost(x):
    return (x - 50) ** 2 + 100


population = [random.uniform(0, 100) for _ in range(100)]

for generation in range(50):
    population.sort(key=cost)
    best = population[0]
    new_population = [best]

    for _ in range(99):
        child = best + random.uniform(-5, 5)
        child = max(0, min(100, child))
        new_population.append(child)

    population = new_population

print("Best production quantity:", round(best, 2))
print("Minimum cost:", round(cost(best), 2))
