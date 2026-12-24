"""Practical 21
Title / Sub Topic: Handle uncertain reasoning using confidence values and probability weights
Description (from supplied PDF): Write a Python program to handle uncertain reasoning by assigning and calculating confidence factors/probability weights to rule-based outcomes.
"""

rules = [
    ("Cloudy sky", "Rain likely", 0.70),
    ("High humidity", "Rain likely", 0.60),
    ("Strong wind", "Rain likely", 0.30)
]

# Combine independent positive confidence values.
combined = 0.0
for _, conclusion, confidence in rules:
    if conclusion == "Rain likely":
        combined = combined + confidence * (1 - combined)

print("Combined confidence for 'Rain likely':", round(combined, 4))
print("Confidence percentage:", round(combined * 100, 2), "%")
# Sample Output:
# Combined confidence for 'Rain likely': 0.874
# Confidence percentage: 87.4 %
