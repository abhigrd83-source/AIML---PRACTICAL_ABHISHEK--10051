"""Practical 30
Title / Sub Topic: Implement a rule-based/distance-based classifier for loan approval and evaluate it with precision, recall, and F1-score
Description (from supplied PDF): Write a Python program to implement a simple distance-based or rule-based classification algorithm for a Loan Approval system and evaluate it using precision, recall, and F1-score.
"""

# Rule-based loan approval example.
applicants = [
    {"income": 50000, "credit_score": 750, "actual": "Yes"},
    {"income": 25000, "credit_score": 620, "actual": "No"},
    {"income": 60000, "credit_score": 700, "actual": "Yes"},
    {"income": 30000, "credit_score": 580, "actual": "No"},
    {"income": 45000, "credit_score": 680, "actual": "Yes"}
]

def classify(person):
    return "Yes" if person["income"] >= 40000 and person["credit_score"] >= 650 else "No"

tp = fp = fn = 0
for person in applicants:
    predicted = classify(person)
    actual = person["actual"]
    if predicted == "Yes" and actual == "Yes": tp += 1
    elif predicted == "Yes" and actual == "No": fp += 1
    elif predicted == "No" and actual == "Yes": fn += 1

precision = tp / (tp + fp) if tp + fp else 0
recall = tp / (tp + fn) if tp + fn else 0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0

print("Predictions:")
for person in applicants:
    print(classify(person))
print(f"Precision: {precision:.2f}")
print(f"Recall: {recall:.2f}")
print(f"F1-score: {f1:.2f}")
# Sample Output:
# Predictions:
# Yes
# No
# Yes
# No
# Yes
# Precision: 1.00
# Recall: 1.00
# F1-score: 1.00
