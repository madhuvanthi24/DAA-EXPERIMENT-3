def kruskal(v, edges):
    parent = list(range(v))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def union(x, y):
        parent[find(x)] = find(y)

    edges.sort(key=lambda x: x[2])

    cost = 0
    print("\nMinimum Spanning Tree:")
    for s, d, w in edges:
        if find(s) != find(d):
            print(s, "-", d, "Weight =", w)
            cost += w
            union(s, d)

    print("Total Cost =", cost)


def prim(v, graph):
    selected = [False] * v
    selected[0] = True
    cost = 0

    print("\nMinimum Spanning Tree:")

    for i in range(v - 1):
        minimum = 9999
        x = y = 0

        for j in range(v):
            if selected[j]:
                for k in range(v):
                    if not selected[k] and graph[j][k] != 0:
                        if graph[j][k] < minimum:
                            minimum = graph[j][k]
                            x = j
                            y = k

        print(x, "-", y, "Weight =", graph[x][y])
        cost += graph[x][y]
        selected[y] = True

    print("Total Cost =", cost)


v = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []
graph = [[0] * v for _ in range(v)]

print("Enter edges (source destination weight):")
for i in range(e):
    print("Edge", i + 1, end=": ")
    s, d, w = map(int, input().split())
    edges.append([s, d, w])
    graph[s][d] = w
    graph[d][s] = w

print("\n1. Prim's Algorithm")
print("2. Kruskal's Algorithm")
choice = int(input("Enter your choice: "))

if choice == 1:
    prim(v, graph)
elif choice == 2:
    kruskal(v, edges)
else:
    print("Invalid Choice")
