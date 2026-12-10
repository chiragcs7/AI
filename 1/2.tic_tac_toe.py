
import random

board = [['-' for i in range(3)] for j in range(3)]

user = random.choice(['X', 'O'])
agent = 'O' if user == 'X' else 'X'

print("You are:", user)
print("Agent is:", agent)
print("X plays first")


def display():
    for row in board:
        print(' '.join(row))
    print()


def win(p):
    for i in range(3):
        if all(board[i][j] == p for j in range(3)):
            return True
        if all(board[j][i] == p for j in range(3)):
            return True

    if board[0][0] == board[1][1] == board[2][2] == p:
        return True

    if board[0][2] == board[1][1] == board[2][0] == p:
        return True

    return False


def full():
    return all(cell != '-' for row in board for cell in row)


def agent_move():
    # Try to win
    for r in range(3):
        for c in range(3):
            if board[r][c] == '-':
                board[r][c] = agent
                if win(agent):
                    return
                board[r][c] = '-'

    # Block user from winning
    for r in range(3):
        for c in range(3):
            if board[r][c] == '-':
                board[r][c] = user
                if win(user):
                    board[r][c] = agent
                    return
                board[r][c] = '-'

    # Choose a random empty position
    empty = [(r, c) for r in range(3)
             for c in range(3) if board[r][c] == '-']

    if empty:
        r, c = random.choice(empty)
        board[r][c] = agent


while True:
    display()

    count = sum(cell != '-' for row in board for cell in row)
    current = 'X' if count % 2 == 0 else 'O'

    if current == user:
        print("Your turn")
        r = int(input("Enter row (1-3): ")) - 1
        c = int(input("Enter column (1-3): ")) - 1

        if 0 <= r < 3 and 0 <= c < 3 and board[r][c] == '-':
            board[r][c] = user
        else:
            print("Invalid position!")
            continue

    else:
        print("Agent's turn")
        agent_move()

    if win(current):
        display()
        print("You win!" if current == user else "Agent wins!")
        break

    if full():
        display()
        print("It's a draw!")
        break
