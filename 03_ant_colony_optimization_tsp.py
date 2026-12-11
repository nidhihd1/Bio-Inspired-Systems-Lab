import random

DISTANCE = [
    [0, 2, 9, 10],
    [2, 0, 6, 4],
    [9, 6, 0, 3],
    [10, 4, 3, 0],
]


def tour_length(tour):
    return sum(
        DISTANCE[tour[i]][tour[(i + 1) % len(tour)]]
        for i in range(len(tour))
    )


def ant_colony_optimization(ants=20, iterations=100, alpha=1, beta=2, rho=0.5, q=100):
    n = len(DISTANCE)
    pheromone = [[1.0] * n for _ in range(n)]
    best_tour, best_cost = None, float("inf")

    for _ in range(iterations):
        tours = []

        for _ in range(ants):
            tour = [random.randrange(n)]
            while len(tour) < n:
                current = tour[-1]
                choices = [city for city in range(n) if city not in tour]
                weights = [
                    (pheromone[current][city] ** alpha)
                    * ((1 / DISTANCE[current][city]) ** beta)
                    for city in choices
                ]
                tour.append(random.choices(choices, weights=weights)[0])

            cost = tour_length(tour)
            tours.append((tour, cost))
            if cost < best_cost:
                best_tour, best_cost = tour[:], cost

        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - rho)

        for tour, cost in tours:
            deposit = q / cost
            for k in range(n):
                a, b = tour[k], tour[(k + 1) % n]
                pheromone[a][b] += deposit
                pheromone[b][a] += deposit

    return best_tour, best_cost


if __name__ == "__main__":
    path, cost = ant_colony_optimization()
    print("Best tour:", path + [path[0]])
    print("Tour length:", cost)
