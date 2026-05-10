# Implementation of Clonal selection algorithm using Python.
 
import random
import matplotlib.pyplot as plt

# Fitness function
def fitness(x):
    return x * x

# Initial population
pop = [random.randint(0, 50) for _ in range(5)]

print("Initial Population:", pop)

best_values = []

for gen in range(5):

    # Sort population by fitness
    pop = sorted(pop, key=fitness, reverse=True)

    # Select top 2
    best = pop[:2]

    # Store best for graph
    best_values.append(best[0])

    # Clone + Mutation
    clones = []

    for i in best:
        for j in range(2):

            mutation = random.randint(-5, 5)

            clone = i + mutation

            clones.append(clone)

    # New population
    pop = best + clones

    print("Generation", gen + 1, ":", pop)

print("\nBest Solution:", max(pop))

# Plot
plt.plot(best_values)
plt.show()