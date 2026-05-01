# Heuristic Alpha-Beta Search for Tic Tac Toe

import math

MAX_DEPTH = 3


def print_board(board):
    for i in range(0, 9, 3):
        print(board[i], board[i + 1], board[i + 2])
    print()


def is_winner(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for cond in win_conditions:
        if board[cond[0]] == board[cond[1]] == board[cond[2]] == player:
            return True

    return False


def is_full(board):
    return "_" not in board


def evaluate(board):
    if is_winner(board, "X"):
        return 10
    if is_winner(board, "O"):
        return -10

    score = 0
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for line in win_conditions:
        x_count = 0
        o_count = 0

        for index in line:
            if board[index] == "X":
                x_count += 1
            elif board[index] == "O":
                o_count += 1

        if x_count > 0 and o_count == 0:
            score += x_count

        if o_count > 0 and x_count == 0:
            score -= o_count

    return score


def heuristic_alpha_beta(board, depth, alpha, beta, is_max):
    if is_winner(board, "X"):
        return 10
    if is_winner(board, "O"):
        return -10
    if is_full(board):
        return 0

    if depth == MAX_DEPTH:
        return evaluate(board)

    if is_max:
        best = -math.inf

        for i in range(9):
            if board[i] == "_":
                board[i] = "X"
                value = heuristic_alpha_beta(board, depth + 1, alpha, beta, False)
                board[i] = "_"

                best = max(best, value)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:
        best = math.inf

        for i in range(9):
            if board[i] == "_":
                board[i] = "O"
                value = heuristic_alpha_beta(board, depth + 1, alpha, beta, True)
                board[i] = "_"

                best = min(best, value)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


def best_move(board):
    best_val = -math.inf
    move = -1

    for i in range(9):
        if board[i] == "_":
            board[i] = "X"
            move_val = heuristic_alpha_beta(board, 0, -math.inf, math.inf, False)
            board[i] = "_"

            if move_val > best_val:
                best_val = move_val
                move = i

    return move


def main():
    board = ["_"] * 9

    print("Tic Tac Toe - Heuristic Alpha-Beta Search")
    print_board(board)

    while True:
        player_move = int(input("Enter position (0-8): "))

        if player_move < 0 or player_move > 8 or board[player_move] != "_":
            print("Invalid move")
            continue

        board[player_move] = "O"

        if is_winner(board, "O"):
            print_board(board)
            print("You win!")
            break

        if is_full(board):
            print_board(board)
            print("Draw")
            break

        ai_move = best_move(board)
        board[ai_move] = "X"

        print("\nAI Move:")
        print_board(board)

        if is_winner(board, "X"):
            print("AI wins!")
            break

        if is_full(board):
            print("Draw")
            break


if __name__ == "__main__":
    main()
