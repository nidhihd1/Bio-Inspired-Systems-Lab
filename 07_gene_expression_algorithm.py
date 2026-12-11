import random


def decode_gene(chromosome):
    """Express a 5-bit chromosome as an integer in the range 0..31."""
    return int(chromosome, 2)


def objective(x):
    """Minimize a sample objective function."""
    return (x - 23) ** 2


def gene_expression_algorithm(pop_size=30, generations=60, crossover_rate=0.8, mutation_rate=0.02):
    population = [
        format(random.randint(0, 31), "05b")
        for _ in range(pop_size)
    ]

    for _ in range(generations):
        population.sort(key=lambda gene: objective(decode_gene(gene)))
        new_population = population[:2]  # Preserve the best expressed genes.

        while len(new_population) < pop_size:
            parent1, parent2 = random.choices(population[: max(2, pop_size // 2)], k=2)

            if random.random() < crossover_rate:
                point = random.randint(1, 4)
                child = parent1[:point] + parent2[point:]
            else:
                child = parent1

            child_bits = list(child)
            for i in range(len(child_bits)):
                if random.random() < mutation_rate:
                    child_bits[i] = "1" if child_bits[i] == "0" else "0"

            new_population.append("".join(child_bits))

        population = new_population

    best_gene = min(population, key=lambda gene: objective(decode_gene(gene)))
    expressed_solution = decode_gene(best_gene)
    return best_gene, expressed_solution, objective(expressed_solution)


if __name__ == "__main__":
    gene, solution, value = gene_expression_algorithm()
    print("Best gene:", gene)
    print("Expressed solution:", solution)
    print("Minimum objective value:", value)
