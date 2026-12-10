
import heapq

n = int(input("Enter number of nodes: "))

graph = []

print("Enter adjacency matrix:")
for i in range(n):
    graph.append(list(map(int, input().split())))

h = list(map(int, input("Enter heuristic values: ").split()))

start = int(input("Enter start node: "))
goal = int(input("Enter goal node: "))

pq = [(h[start], 0, start, [start])]
visited = []

while pq:
    f, g, node, path = heapq.heappop(pq)

    if node in visited:
        continue

    visited.append(node)

    print("Node:", node, "g:", g, "h:", h[node], "f:", f)

    if node == goal:
        print("\nBest path:", path)
        print("Total cost:", g)
        break

    for i in range(n):
        if graph[node][i] > 0 and i not in visited:
            cost = g + graph[node][i]
            priority = cost + h[i]

            heapq.heappush(
                pq, (priority, cost, i, path + [i])
            )

else:
    print("No path found!")
