# Monte Carlo Tree Search for Tic Tac Toe

import random
import math

AI = "X"
PLAYER = "O"
EMPTY = "_"


def print_board(board):
    for i in range(0, 9, 3):
        print(board[i], board[i + 1], board[i + 2])
    print()


def available_moves(board):
    return [i for i in range(9) if board[i] == EMPTY]


def is_winner(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True

    return False


def is_terminal(board):
    return is_winner(board, AI) or is_winner(board, PLAYER) or len(available_moves(board)) == 0


def result_score(board):
    if is_winner(board, AI):
        return 1
    if is_winner(board, PLAYER):
        return -1
    return 0


def random_playout(board, current_player):
    temp_board = board[:]
    player = current_player

    while not is_terminal(temp_board):
        moves = available_moves(temp_board)
        move = random.choice(moves)
        temp_board[move] = player

        if player == AI:
            player = PLAYER
        else:
            player = AI

    return result_score(temp_board)


def mcts_best_move(board, simulations=1000):
    moves = available_moves(board)
    move_scores = {}

    for move in moves:
        total_score = 0

        for _ in range(simulations):
            temp_board = board[:]
            temp_board[move] = AI

            score = random_playout(temp_board, PLAYER)
            total_score += score

        move_scores[move] = total_score

    best = max(move_scores, key=move_scores.get)
    return best, move_scores


def main():
    board = [EMPTY] * 9

    print("Tic Tac Toe - Monte Carlo Tree Search")
    print_board(board)

    while True:
        player_move = int(input("Enter position (0-8): "))

        if player_move < 0 or player_move > 8 or board[player_move] != EMPTY:
            print("Invalid move")
            continue

        board[player_move] = PLAYER

        if is_winner(board, PLAYER):
            print_board(board)
            print("You win!")
            break

        if len(available_moves(board)) == 0:
            print_board(board)
            print("Draw")
            break

        ai_move, scores = mcts_best_move(board, simulations=500)
        board[ai_move] = AI

        print("\nAI Move:", ai_move)
        print("Move Scores:", scores)
        print_board(board)

        if is_winner(board, AI):
            print("AI wins!")
            break

        if len(available_moves(board)) == 0:
            print("Draw")
            break


if __name__ == "__main__":
    main()
