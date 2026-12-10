
import random

def heuristic(board):
    count = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                count += 1

    return count


def hill_climbing(n):
    board = [random.randint(0, n - 1) for i in range(n)]

    while heuristic(board) != 0:
        best = list(board)
        min_h = heuristic(board)

        for col in range(n):
            old = board[col]

            for row in range(n):
                board[col] = row
                h = heuristic(board)

                if h < min_h:
                    min_h = h
                    best = list(board)

            board[col] = old

        if min_h >= heuristic(board):
            board = [random.randint(0, n - 1) for i in range(n)]
        else:
            board = best

    return board


def display(board):
    n = len(board)

    for i in range(n):
        for j in range(n):
            print("Q" if board[j] == i else ".", end=" ")
        print()


solution = hill_climbing(8)

print("8 Queens Solution:")
display(solution)
print("Heuristic value:", heuristic(solution))
