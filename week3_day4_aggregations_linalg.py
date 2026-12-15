# Week 3 - Day 4: Aggregations & basic linear algebra

import numpy as np

# Rows = students/days, Columns = metrics
scores = np.array([
    [80, 90, 85],
    [70, 75, 95],
    [88, 92, 84],
])

print("Scores:\n", scores)
print(f"Overall -> Mean: {scores.mean():.2f}, Min: {scores.min()}, Max: {scores.max()}, Std: {scores.std():.2f}")
print("Column means (axis=0):", np.round(scores.mean(axis=0), 2))
print("Row means (axis=1):   ", np.round(scores.mean(axis=1), 2))

# Dot product & matrix multiplication
vec_a = np.array([1, 2, 3])
vec_b = np.array([4, 5, 6])
print("\nDot product (vec_a . vec_b):", np.dot(vec_a, vec_b))

mat_a = np.array([[1, 2], [3, 4]])
mat_b = np.array([[2, 0], [1, 3]])
print("Matrix multiplication (mat_a @ mat_b):\n", mat_a @ mat_b)