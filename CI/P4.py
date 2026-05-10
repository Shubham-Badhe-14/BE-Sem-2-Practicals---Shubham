import random
from deap import base, creator, tools, algorithms

creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Individual", list, fitness=creator.FitnessMax)

toolbox = base.Toolbox()

toolbox.register("attr", random.randint, 0, 1)

toolbox.register("individual",
                 tools.initRepeat,
                 creator.Individual,
                 toolbox.attr,
                 10)

toolbox.register("population",
                 tools.initRepeat,
                 list,
                 toolbox.individual)

# Fitness Function
def fitness(ind):
    return (sum(ind),)

toolbox.register("evaluate", fitness)
toolbox.register("mate", tools.cxTwoPoint)
toolbox.register("mutate", tools.mutFlipBit, indpb=0.1)
toolbox.register("select", tools.selTournament, tournsize=3)

# Initial Population
pop = toolbox.population(n=20)

print("Initial Population:\n")

for i in pop:
    print(i)

# Run GA
algorithms.eaSimple(pop,
                    toolbox,
                    cxpb=0.5,
                    mutpb=0.2,
                    ngen=20,
                    verbose=False)


# Best Individual
best = tools.selBest(pop, 1)[0]

print("\nBest Individual:", best)
print("Fitness:", sum(best))