
import random
import math

# City coordinates
cities = [(0, 0), (2, 3), (5, 2), (6, 6), (8, 3)]
n = len(cities)

# Parameters
ants = 5
iterations = 50
alpha = 1
beta = 2
rho = 0.5
Q = 100

# Calculate distances
dist = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        dist[i][j] = math.dist(cities[i], cities[j])

# Initialize pheromones
pheromone = [[1.0] * n for _ in range(n)]

best_route = []
best_distance = float('inf')

# ACO algorithm
for _ in range(iterations):

    routes = []

    for ant in range(ants):

        start = random.randrange(n)
        route = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        while unvisited:

            current = route[-1]
            weights = []

            for city in unvisited:
                weight = (pheromone[current][city] ** alpha) * \
                         ((1 / dist[current][city]) ** beta)
                weights.append(weight)

            next_city = random.choices(
                unvisited, weights=weights, k=1
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        route.append(start)

        length = sum(
            dist[route[i]][route[i + 1]]
            for i in range(n)
        )

        routes.append((route, length))

        if length < best_distance:
            best_distance = length
            best_route = route[:]

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    # Pheromone deposit
    for route, length in routes:
        deposit = Q / length

        for i in range(n):
            a = route[i]
            b = route[i + 1]
            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

# Display result
print("Best Route:", best_route)
print("Shortest Distance:", round(best_distance, 2))
