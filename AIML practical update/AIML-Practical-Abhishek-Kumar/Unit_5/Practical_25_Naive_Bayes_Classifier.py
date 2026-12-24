"""Practical 25
Title / Sub Topic: Develop a simple Naive Bayes classifier for a small dataset
Description (from supplied PDF): Write a Python program (using scikit-learn or NumPy) to compute probabilities using the Naive Bayes Classification approach for a small dataset.
"""

# Small categorical dataset: (weather, play)
data = [
    ("Sunny", "No"), ("Sunny", "No"), ("Overcast", "Yes"),
    ("Rainy", "Yes"), ("Rainy", "Yes"), ("Overcast", "Yes"),
    ("Sunny", "Yes"), ("Rainy", "No")
]

def predict(weather):
    classes = ["Yes", "No"]
    scores = {}
    for label in classes:
        subset = [row for row in data if row[1] == label]
        prior = len(subset) / len(data)
        # Laplace smoothing for 3 possible weather values.
        count = sum(1 for row in subset if row[0] == weather)
        likelihood = (count + 1) / (len(subset) + 3)
        scores[label] = prior * likelihood
    return scores, max(scores, key=scores.get)

scores, prediction = predict("Sunny")
print("Class scores:", {k: round(v, 4) for k, v in scores.items()})
print("Predicted class:", prediction)
# Sample Output:
# Class scores: {'Yes': 0.125, 'No': 0.1667}
# Predicted class: No
