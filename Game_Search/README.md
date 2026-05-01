Minimax Algorithm - Tic Tac Toe

Name: Tanvi Gajula
Roll Number: SE24UCSE025

Objective

To implement the Minimax algorithm for decision making in a two-player zero-sum game.

Description

This program implements Tic Tac Toe using Minimax algorithm.

- X = AI (MAX)
- O = Player (MIN)

The AI chooses optimal moves by exploring the game tree.

Run

python3 minimax.py


Alpha-Beta Pruning

This program improves Minimax by pruning unnecessary branches using alpha and beta values.

It produces the same result as Minimax but is more efficient.


Heuristic Alpha-Beta Search

This program uses depth-limited alpha-beta search.
Instead of searching the full game tree, it evaluates the board using a heuristic function at a fixed depth.

The evaluation function checks possible winning lines and gives scores based on the advantage of the AI player.


Monte Carlo Tree Search

This program implements a simple Monte Carlo Tree Search approach for Tic Tac Toe.

For each possible AI move, the program performs many random simulations from that move.
Each move receives a score based on the number of simulated wins, losses, and draws.
The AI selects the move with the highest score.

This demonstrates probabilistic decision-making in game search.
