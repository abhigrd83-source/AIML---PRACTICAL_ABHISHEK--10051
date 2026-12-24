"""Practical 16
Title / Sub Topic: Represent knowledge using a Semantic Network and infer new facts using Forward Chaining
Description (from supplied PDF): Write a Python program to represent knowledge using a Semantic Network (as a graph/dictionary) and infer new facts using Forward Chaining.
"""

# Semantic network represented as subject -> relation -> object.
facts = {
    ("Bird", "is_a", "Animal"),
    ("Sparrow", "is_a", "Bird"),
    ("Animal", "needs", "Food")
}

# Forward chaining: repeatedly inherit properties until no new facts appear.
changed = True
while changed:
    changed = False
    new_facts = set()
    for subject, relation, parent in facts:
        if relation == "is_a":
            for p_subject, p_relation, obj in facts:
                if p_subject == parent and p_relation == "needs":
                    inferred = (subject, "needs", obj)
                    if inferred not in facts:
                        new_facts.add(inferred)
    if new_facts:
        facts.update(new_facts)
        changed = True

print("Inferred facts:")
for fact in sorted(f for f in facts if f[1] == "needs" and f[0] != "Animal"):
    print(fact)
# Sample Output:
# Inferred facts:
# ('Bird', 'needs', 'Food')
# ('Sparrow', 'needs', 'Food')
