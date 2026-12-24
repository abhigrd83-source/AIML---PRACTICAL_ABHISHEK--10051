"""Practical 23
Title / Sub Topic: Implement a 3x3 Tic-Tac-Toe game-playing agent using Min-Max game-tree heuristics
Description (from supplied PDF): Write a Python program to implement a 3x3 Tic-Tac-Toe game-playing agent using the Min-Max algorithm (adversarial search).
"""

# Minimax chooses the best move for X on an empty 3x3 board.
WIN_LINES = [(0,1,2), (3,4,5), (6,7,8),
             (0,3,6), (1,4,7), (2,5,8),
             (0,4,8), (2,4,6)]

def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None

def minimax(board, is_max):
    result = winner(board)
    if result == "X": return 1
    if result == "O": return -1
    if " " not in board: return 0
    scores = []
    for i in range(9):
        if board[i] == " ":
            board[i] = "X" if is_max else "O"
            scores.append(minimax(board, not is_max))
            board[i] = " "
    return max(scores) if is_max else min(scores)

board = [" "] * 9
best_score, best_move = -2, None
for i in range(9):
    board[i] = "X"
    score = minimax(board, False)
    board[i] = " "
    if score > best_score:
        best_score, best_move = score, i

print("Best move for X (row, column):", (best_move // 3 + 1, best_move % 3 + 1))
print("Minimax score:", best_score)
# Sample Output:
# Best move for X (row, column): (1, 1)
# Minimax score: 0
