"""Practical 26
Title / Sub Topic: Apply Min-Max Scaling and Standardization techniques to numerical data
Description (from supplied PDF): Write a Python program (using pandas/scikit-learn) to normalize numerical data using Min-Max Scaling and Standardization.
"""

import numpy as np

data = np.array([10, 20, 30, 40, 50], dtype=float)
min_max = (data - data.min()) / (data.max() - data.min())
standardized = (data - data.mean()) / data.std()

print("Original:", data)
print("Min-Max scaled:", np.round(min_max, 2))
print("Standardized:", np.round(standardized, 2))
# Sample Output:
# Original: [10. 20. 30. 40. 50.]
# Min-Max scaled: [0.   0.25 0.5  0.75 1.  ]
# Standardized: [-1.41 -0.71  0.    0.71  1.41]
