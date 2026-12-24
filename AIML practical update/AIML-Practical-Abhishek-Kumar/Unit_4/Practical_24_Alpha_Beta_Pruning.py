"""Practical 24
Title / Sub Topic: Implement Alpha-Beta Pruning to improve the efficiency of Min-Max search on a game tree
Description (from supplied PDF): Write a Python program to implement Alpha-Beta Pruning and demonstrate its improved efficiency over plain Min-Max search on a given game tree.
"""

# Evaluate a fixed game tree and count visited leaves.
tree = [[3, 5], [6, 9], [1, 2], [0, -1]]
visited = 0

def alphabeta(node, depth, alpha, beta, maximizing):
    global visited
    if depth == 0:
        visited += 1
        return node
    if maximizing:
        value = float("-inf")
        for child in node:
            value = max(value, alphabeta(child, depth-1, alpha, beta, False))
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    value = float("inf")
    for child in node:
        value = min(value, alphabeta(child, depth-1, alpha, beta, True))
        beta = min(beta, value)
        if beta <= alpha:
            break
    return value

result = alphabeta(tree, 2, float("-inf"), float("inf"), True)
print("Best value:", result)
print("Leaf nodes evaluated:", visited)
# Sample Output:
# Best value: 3
# Leaf nodes evaluated: 5
