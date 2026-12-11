import random


def objective(x):
    return x * x + 4 * x + 4  # Minimum at x = -2


def cuckoo_search(n=25, iterations=100, discovery_probability=0.25, step=0.5):
    nests = [random.uniform(-10, 10) for _ in range(n)]
    best = min(nests, key=objective)

    for _ in range(iterations):
        for i in range(n):
            candidate = nests[i] + step * random.gauss(0, 1)
            candidate = max(-10, min(10, candidate))
            j = random.randrange(n)

            if objective(candidate) < objective(nests[j]):
                nests[j] = candidate
            if objective(candidate) < objective(best):
                best = candidate

        count = max(1, int(discovery_probability * n))
        worst = sorted(range(n), key=lambda i: objective(nests[i]), reverse=True)
        for i in worst[:count]:
            nests[i] = random.uniform(-10, 10)

        candidate = min(nests, key=objective)
        if objective(candidate) < objective(best):
            best = candidate

    return best, objective(best)


if __name__ == "__main__":
    solution, value = cuckoo_search()
    print("Best solution:", round(solution, 6))
    print("Minimum value:", round(value, 8))
