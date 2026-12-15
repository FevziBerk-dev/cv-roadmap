# Week 3 - Day 5: Representing grayscale (2D) & RGB (3D) images as NumPy arrays

import numpy as np

# 4x4 synthetic grayscale image (0 = black, 255 = white)
gray = np.array([
    [20,  20,  20,  20],
    [20, 180, 200,  20],
    [20, 220, 240,  20],
    [20,  20,  20,  20],
], dtype=np.uint8)

# Safe brightness adjustment (prevents uint8 overflow)
brighter = np.clip(gray.astype(np.int16) + 40, 0, 255).astype(np.uint8)
inverted = 255 - gray
cropped = gray[1:3, 1:3]

print("Original Grayscale (4x4):\n", gray)
print("\nBrightened (+40, clipped to 255):\n", brighter)
print("\nInverted (255 - pixel):\n", inverted)
print("\nCropped Center (2x2):\n", cropped)

# 2x2 synthetic RGB image -> shape (height, width, channels)
rgb = np.zeros((2, 2, 3), dtype=np.uint8)
rgb[0, 0] = [255, 0, 0]    # Red
rgb[0, 1] = [0, 255, 0]    # Green
rgb[1, 0] = [0, 0, 255]    # Blue
rgb[1, 1] = [255, 255, 0]  # Yellow

print(f"\nRGB Image shape: {rgb.shape}, dtype: {rgb.dtype}")
print("Top-left pixel (Red):", rgb[0, 0])