
import heapq

goal = [[1, 2, 3], [8, 0, 4], [7, 6, 5]]


def manhattan(state):
    distance = 0

    for i in range(3):
        for j in range(3):
            val = state[i][j]

            if val != 0:
                x, y = next(
                    (r, c) for r in range(3)
                    for c in range(3) if goal[r][c] == val
                )
                distance += abs(i - x) + abs(j - y)

    return distance


def misplaced(state):
    count = 0

    for i in range(3):
        for j in range(3):
            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1

    return count


def neighbors(state):
    x, y = next(
        (i, j) for i in range(3)
        for j in range(3) if state[i][j] == 0
    )

    result = []

    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nx, ny = x + dx, y + dy

        if 0 <= nx < 3 and 0 <= ny < 3:
            new = [row[:] for row in state]
            new[x][y], new[nx][ny] = new[nx][ny], new[x][y]
            result.append(new)

    return result


def solve(start, heuristic):
    pq = [(heuristic(start), 0, start)]
    visited = set()

    while pq:
        f, g, current = heapq.heappop(pq)

        key = tuple(map(tuple, current))

        if key in visited:
            continue

        visited.add(key)

        if current == goal:
            return "Solved", g

        for next_state in neighbors(current):
            new_key = tuple(map(tuple, next_state))

            if new_key not in visited:
                ng = g + 1
                nf = ng + heuristic(next_state)
                heapq.heappush(pq, (nf, ng, next_state))

    return "No solution", -1


# Get initial state
start = []

print("Enter initial state:")
for i in range(3):
    start.append(list(map(int, input().split())))

result1, moves1 = solve(start, manhattan)
result2, moves2 = solve(start, misplaced)

print("\nManhattan Algorithm:", result1, "Moves:", moves1)
print("Misplaced Tiles Algorithm:", result2, "Moves:", moves2)
