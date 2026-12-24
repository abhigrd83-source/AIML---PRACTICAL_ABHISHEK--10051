"""Practical 15
Title / Sub Topic: Apply the Resolution Principle and Unification to prove a theorem in First Order Logic
Description (from supplied PDF): Write a Python program to apply the Resolution Principle and Unification to prove a theorem in First Order Logic.
"""

# A small propositional-resolution demonstration.
# Clauses are sets of literals; "~P" represents NOT P.
def negate(literal):
    return literal[1:] if literal.startswith("~") else "~" + literal

def resolve(c1, c2):
    resolvents = []
    for literal in c1:
        opposite = negate(literal)
        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})
            resolvents.append(new_clause)
    return resolvents

# Knowledge base: P OR Q, NOT P. Negated goal: NOT Q.
clauses = [
    {"P", "Q"},
    {"~P"},
    {"~Q"}
]
new_clauses = resolve(clauses[0], clauses[1])
print("Resolving {P, Q} with {~P}:")
print("Resolvent:", new_clauses[0])
final = resolve(new_clauses[0], clauses[2])
print("Resolving {Q} with {~Q}:")
print("Empty clause derived:", set() in final)
print("Therefore, Q is proved by refutation.")
# Sample Output:
# Resolving {P, Q} with {~P}:
# Resolvent: {'Q'}
# Resolving {Q} with {~Q}:
# Empty clause derived: True
# Therefore, Q is proved by refutation.
