
import random
import math

def heuristic(board):
    count = 0

    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                count += 1

    return count


def simulated_annealing():
    board = [random.randint(0, 7) for i in range(8)]
    best = board[:]

    temperature = 100
    cooling = 0.99

    for i in range(10000):
        if heuristic(board) == 0:
            break

        new_board = board[:]

        col = random.randint(0, 7)
        new_board[col] = random.randint(0, 7)

        change = heuristic(new_board) - heuristic(board)

        if change < 0 or random.random() < math.exp(-change / temperature):
            board = new_board

        if heuristic(board) < heuristic(best):
            best = board[:]

        temperature *= cooling

    return best


def display(board):
    for row in range(8):
        for col in range(8):
            print("Q" if board[col] == row else "-", end=" ")
        print()


solution = simulated_annealing()

print("Best Board:")
display(solution)

if heuristic(solution) == 0:
    print("Solution found!")
else:
    print("No solution found!")
