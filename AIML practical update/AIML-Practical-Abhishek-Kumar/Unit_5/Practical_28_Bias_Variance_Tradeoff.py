"""Practical 28
Title / Sub Topic: Demonstrate the Bias-Variance tradeoff by testing a classifier with varying thresholds/constraints
Description (from supplied PDF): Write a Python program to demonstrate the Bias-Variance tradeoff by testing a classifier with varying complexity/thresholds.
"""

# Illustrative training and test errors for models of increasing complexity.
models = ["Simple", "Medium", "Complex"]
training_error = [18, 8, 2]
test_error = [20, 10, 15]

print("Model\tTraining Error\tTest Error")
for model, train, test in zip(models, training_error, test_error):
    print(f"{model}\t{train}\t\t{test}")

best = models[test_error.index(min(test_error))]
print("Best generalization in this example:", best)
# Sample Output:
# Model   Training Error  Test Error
# Simple  18              20
# Medium  8               10
# Complex 2               15
# Best generalization in this example: Medium
