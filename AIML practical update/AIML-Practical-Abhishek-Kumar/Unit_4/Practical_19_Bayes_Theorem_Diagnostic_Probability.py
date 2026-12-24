"""Practical 19
Title / Sub Topic: Calculate conditional and posterior probabilities using Bayes' Theorem for a diagnostic scenario
Description (from supplied PDF): Write a Python program to calculate conditional and posterior probabilities using Bayes' Theorem for a given diagnostic scenario.
"""

# Example: disease test
p_disease = 0.01
p_positive_given_disease = 0.90
p_positive_given_no_disease = 0.05

p_positive = (p_positive_given_disease * p_disease +
              p_positive_given_no_disease * (1 - p_disease))
posterior = (p_positive_given_disease * p_disease) / p_positive

print(f"P(Positive) = {p_positive:.4f}")
print(f"P(Disease | Positive) = {posterior:.4f}")
print(f"Posterior percentage = {posterior * 100:.2f}%")
# Sample Output:
# P(Positive) = 0.0585
# P(Disease | Positive) = 0.1538
# Posterior percentage = 15.38%
