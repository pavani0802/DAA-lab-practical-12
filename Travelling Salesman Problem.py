from itertools import permutations

n = int(input("Enter number of cities: "))

print("Enter cost matrix:")
cost = []

for i in range(n):
    row = list(map(int, input().split()))
    cost.append(row)

min_cost = float('inf')
best_path = []

cities = list(range(1, n))

for path in permutations(cities):
    tour = [0] + list(path) + [0]
    total_cost = 0

    for i in range(len(tour) - 1):
        total_cost += cost[tour[i]][tour[i + 1]]

    if total_cost < min_cost:
        min_cost = total_cost
        best_path = tour

print("Minimum cost:", min_cost)
print("Best path:", end=" ")

for city in best_path:
    print(city, end=" ")