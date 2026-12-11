import random


def fitness(x):
    return x * x


def parallel_cellular_algorithm(size=20, iterations=50):
    cells = [random.randint(0, 31) for _ in range(size)]

    for _ in range(iterations):
        old = cells[:]
        new = old[:]

        for i in range(size):
            left = old[(i - 1) % size]
            right = old[(i + 1) % size]
            neighborhood_best = max((left, old[i], right), key=fitness)
            candidate = max(
                0,
                min(31, neighborhood_best + random.choice([-1, 0, 1]))
            )

            if fitness(candidate) > fitness(old[i]):
                new[i] = candidate

        cells = new

    best = max(cells, key=fitness)
    return best, fitness(best)


if __name__ == "__main__":
    solution, value = parallel_cellular_algorithm()
    print("Best cell solution:", solution)
    print("Maximum fitness:", value)
