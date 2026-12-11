import random


def fitness(x):
    return x * x


def genetic_algorithm(pop_size=20, generations=50, crossover_rate=0.8, mutation_rate=0.02):
    population = [random.randint(0, 31) for _ in range(pop_size)]

    for _ in range(generations):
        population.sort(key=fitness, reverse=True)
        new_population = population[:2]  # Elitism

        while len(new_population) < pop_size:
            parent1, parent2 = random.choices(population[:10], k=2)
            bits1, bits2 = format(parent1, "05b"), format(parent2, "05b")

            if random.random() < crossover_rate:
                point = random.randint(1, 4)
                child1 = int(bits1[:point] + bits2[point:], 2)
                child2 = int(bits2[:point] + bits1[point:], 2)
            else:
                child1, child2 = parent1, parent2

            for child in (child1, child2):
                bits = list(format(child, "05b"))
                for i in range(5):
                    if random.random() < mutation_rate:
                        bits[i] = "1" if bits[i] == "0" else "0"
                new_population.append(int("".join(bits), 2))
                if len(new_population) == pop_size:
                    break

        population = new_population

    best = max(population, key=fitness)
    return best, fitness(best)


if __name__ == "__main__":
    solution, value = genetic_algorithm()
    print("Best solution:", solution)
    print("Maximum fitness:", value)
