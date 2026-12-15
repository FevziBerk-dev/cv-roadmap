# Week 3 - Day 3: Vectorized operations & broadcasting

import time
import numpy as np

size = 200_000
py_list = list(range(size))
np_arr = np.arange(size)

# Standard Python loop timing
t0 = time.perf_counter()
py_result = [x * 2 + 10 for x in py_list]
t1 = time.perf_counter()

# NumPy vectorized timing
t2 = time.perf_counter()
np_result = np_arr * 2 + 10
t3 = time.perf_counter()

print(f"Python list loop: {(t1 - t0) * 1000:.2f} ms")
print(f"NumPy vectorized: {(t3 - t2) * 1000:.2f} ms")

# Broadcasting example: adding brightness to a 3x3 pixel block
pixels = np.array([
    [50, 80, 110],
    [60, 90, 120],
    [70, 100, 130],
])
brightened = pixels + 25
print("\nOriginal Pixels:\n", pixels)
print("Brightened (+25 via broadcasting):\n", brightened)