import random


def objective(x):
    return x * x


def particle_swarm_optimization(n=30, iterations=100, w=0.7, c1=1.5, c2=1.5):
    positions = [random.uniform(-10, 10) for _ in range(n)]
    velocities = [random.uniform(-1, 1) for _ in range(n)]
    personal_best = positions[:]
    personal_values = [objective(x) for x in positions]

    best_index = min(range(n), key=lambda i: personal_values[i])
    global_best = positions[best_index]

    for _ in range(iterations):
        for i in range(n):
            r1, r2 = random.random(), random.random()
            velocities[i] = (
                w * velocities[i]
                + c1 * r1 * (personal_best[i] - positions[i])
                + c2 * r2 * (global_best - positions[i])
            )
            positions[i] += velocities[i]
            value = objective(positions[i])

            if value < personal_values[i]:
                personal_best[i] = positions[i]
                personal_values[i] = value

            if value < objective(global_best):
                global_best = positions[i]

    return global_best, objective(global_best)


if __name__ == "__main__":
    position, value = particle_swarm_optimization()
    print("Best position:", round(position, 6))
    print("Minimum value:", round(value, 8))
