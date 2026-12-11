import random


def objective(x):
    return x * x


def grey_wolf_optimizer(wolves=25, iterations=100, low=-10, high=10):
    positions = [random.uniform(low, high) for _ in range(wolves)]

    for iteration in range(iterations):
        ranked = sorted(positions, key=objective)
        alpha, beta, delta = ranked[:3]
        a = 2 - 2 * iteration / iterations
        updated = []

        for x in positions:
            candidates = []
            for leader in (alpha, beta, delta):
                r1, r2 = random.random(), random.random()
                A = 2 * a * r1 - a
                C = 2 * r2
                candidates.append(leader - A * abs(C * leader - x))

            new_x = sum(candidates) / 3
            updated.append(max(low, min(high, new_x)))

        positions = updated

    best = min(positions, key=objective)
    return best, objective(best)


if __name__ == "__main__":
    solution, value = grey_wolf_optimizer()
    print("Best solution:", round(solution, 6))
    print("Minimum value:", round(value, 8))
