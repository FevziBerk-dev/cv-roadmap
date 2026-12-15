# Week 3 - Day 2: Indexing, slicing, boolean masking & reshaping

import numpy as np

grid = np.arange(1, 17).reshape(4, 4)
print("Original 4x4 Grid:\n", grid)

# Slice center 2x2 sub-region (similar to cropping an image)
center_crop = grid[1:3, 1:3]
print("\nCenter 2x2 Crop:\n", center_crop)

# Boolean masking: values greater than 10
high_values = grid[grid > 10]
print("\nValues > 10:", high_values)

# Transpose and flatten
print("\nTransposed Grid:\n", grid.T)
print("\nFlattened:", grid.flatten())