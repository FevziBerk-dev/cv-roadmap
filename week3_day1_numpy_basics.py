# Week 3 - Day 1: NumPy basics & array creation

import numpy as np

hours_1d = np.array([1.5, 2.0, 2.5, 3.0])
matrix_2d = np.array([[10, 20, 30], [40, 50, 60]])

zeros_grid = np.zeros((2, 3), dtype=int)
ones_grid = np.ones((2, 2), dtype=int)
even_nums = np.arange(0, 12, 2)

print("1D Array:", hours_1d)
print("2D Matrix:\n", matrix_2d)
print(f"Shape: {matrix_2d.shape} | Dimensions: {matrix_2d.ndim} | Type: {matrix_2d.dtype}")
print("Zeros (2x3):\n", zeros_grid)
print("Ones (2x2):\n", ones_grid)
print("Arange (0 to 10 step 2):", even_nums)