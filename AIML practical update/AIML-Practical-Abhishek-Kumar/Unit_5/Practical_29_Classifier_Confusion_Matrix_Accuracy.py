"""Practical 29
Title / Sub Topic: Calculate the accuracy of a classifier using a confusion matrix (TP, TN, FP, FN)
Description (from supplied PDF): Write a Python program to calculate the accuracy of a classifier using a confusion matrix (True Positive, True Negative, False Positive, False Negative) and display the accuracy percentage.
"""

# Example confusion matrix values
TP = 40
TN = 50
FP = 5
FN = 5

accuracy = (TP + TN) / (TP + TN + FP + FN) * 100
print("True Positive:", TP)
print("True Negative:", TN)
print("False Positive:", FP)
print("False Negative:", FN)
print(f"Accuracy: {accuracy:.2f}%")
# Sample Output:
# True Positive: 40
# True Negative: 50
# False Positive: 5
# False Negative: 5
# Accuracy: 90.00%
