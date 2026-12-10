
def dls(node, goal, depth, graph, visited):
    visited.append(node)

    if node == goal:
        return True

    if depth == 0:
        return False

    for child in graph[node]:
        if dls(child, goal, depth - 1, graph, visited):
            return True

    return False


def iddfs(start, goal, limit, graph):
    for depth in range(limit + 1):
        visited = []

        found = dls(start, goal, depth, graph, visited)

        print("Depth", depth, ":", " -> ".join(visited))

        if found:
            print("Goal Found!")
            return

    print("Goal Not Found!")


# Create graph
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    data = input("Enter node and children: ").split()
    graph[data[0]] = data[1:]


start = input("Enter start node: ")
goal = input("Enter goal node: ")
limit = int(input("Enter depth limit: "))

print("\nIDDFS Traversal:")
iddfs(start, goal, limit, graph)
