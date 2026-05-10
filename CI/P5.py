import random
import numpy as np

# Distance matrix (4 cities)
dist = np.array([
    [0, 2, 9, 10],
    [2, 0, 6, 4],
    [9, 6, 0, 8],
    [10, 4, 8, 0]
])

n = len(dist)

# Parameters
ants = 4
iterations = 10
alpha = 1      # pheromone importance
beta = 2       # distance importance
evap = 0.5     # evaporation rate

# Pheromone matrix
pher = np.ones((n, n))

best_path = None
best_cost = float('inf')

for it in range(iterations):

    all_paths = []
    all_costs = []

    for a in range(ants):

        visited = [random.randint(0, n-1)]
        
        while len(visited) < n:
            i = visited[-1]
            probs = []
            
            for j in range(n):
                if j not in visited:
                    p = (pher[i][j]**alpha) * ((1/dist[i][j])**beta)
                else:
                    p = 0
                probs.append(p)

            probs = np.array(probs)
            probs = probs / probs.sum()

            next_city = np.random.choice(range(n), p=probs)
            visited.append(next_city)

        # complete tour
        cost = 0
        for i in range(n-1):
            cost += dist[visited[i]][visited[i+1]]
        cost += dist[visited[-1]][visited[0]]

        all_paths.append(visited)
        all_costs.append(cost)

        if cost < best_cost:
            best_cost = cost
            best_path = visited

    # Evaporation
    pher = pher * (1 - evap)

    # Add pheromone
    for k in range(ants):
        path = all_paths[k]
        cost = all_costs[k]

        for i in range(n-1):
            pher[path[i]][path[i+1]] += 1 / cost

        pher[path[-1]][path[0]] += 1 / cost

    print("Iteration", it+1, "Best Cost:", best_cost)

print("\nBest Path:", best_path)
print("Best Cost:", best_cost)