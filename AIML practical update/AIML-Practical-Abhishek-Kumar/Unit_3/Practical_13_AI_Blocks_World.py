"""Practical 13
Title / Sub Topic: Represent the classic AI Blocks World Problem and check the validity of stacking states
Description (from supplied PDF): Write a Python program to represent the classic AI Blocks World Problem and check the validity of stacking states (on, clear, on_table).
"""

# Check whether a simple Blocks World state is valid.
on = {"A": "B", "B": "table", "C": "table"}
blocks = {"A", "B", "C"}

def is_valid(state):
    # Each block can be directly on only one support, and no block supports itself.
    for block, support in state.items():
        if block not in blocks or (support != "table" and support not in blocks):
            return False
        if block == support:
            return False
    # Detect cycles by following each block's support chain.
    for start in blocks:
        seen = set()
        current = start
        while current in state and state[current] != "table":
            if current in seen:
                return False
            seen.add(current)
            current = state[current]
    return True

print("Blocks World State:", on)
print("Is the state valid?", is_valid(on))
# Sample Output:
# Blocks World State: {'A': 'B', 'B': 'table', 'C': 'table'}
# Is the state valid? True
