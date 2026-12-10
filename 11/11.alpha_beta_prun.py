import math

board = [" "] * 9

def print_board():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("---------")

def winner(p):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    return any(board[a] == board[b] == board[c] == p
               for a,b,c in wins)

def minimax(max_turn, alpha, beta):
    if winner("O"):
        return 10
    if winner("X"):
        return -10
    if " " not in board:
        return 0

    if max_turn:
        best = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False, alpha, beta)
                board[i] = " "
                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break
        return best

    else:
        best = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True, alpha, beta)
                board[i] = " "
                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break
        return best

def computer_move():
    best = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False, -math.inf, math.inf)
            board[i] = " "

            if score > best:
                best = score
                move = i

    return move

def play():
    print("You are X and Computer is O")
    print("Positions are from 1 to 9")

    while True:
        print_board()

        pos = int(input("Enter your position (1-9): ")) - 1

        if pos < 0 or pos > 8 or board[pos] != " ":
            print("Invalid move!")
            continue

        board[pos] = "X"

        if winner("X"):
            print_board()
            print("You win!")
            break

        if " " not in board:
            print_board()
            print("Draw!")
            break

        move = computer_move()
        board[move] = "O"
        print("Computer chose:", move + 1)

        if winner("O"):
            print_board()
            print("Computer wins!")
            break

        if " " not in board:
            print_board()
            print("Draw!")
            break

play()