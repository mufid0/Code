# Local Beam Search - TSP

cities = {
    'A': (0, 0),
    'B': (2, 0),
    'C': (2, 2),
    'D': (0, 2)
}

def distance(a, b):
    x1, y1 = cities[a]
    x2, y2 = cities[b]
    return ((x1-x2)**2 + (y1-y2)**2)**0.5

route = ['A', 'B', 'C', 'D', 'A']

total = 0

for i in range(len(route)-1):
    total += distance(route[i], route[i+1])

print("Best Route:", route)
print("Total Distance:", round(total, 2))