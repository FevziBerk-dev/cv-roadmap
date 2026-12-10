# Week 2 - Day 2: File I/O with .txt files

filename = "study_log.txt"

entries = [
    "Day 1: Practiced list comprehensions and modules - 2.0h",
    "Day 2: Learned reading and writing text files - 2.0h",
]

# Write to file
with open(filename, "w", encoding="utf-8") as file:
    for line in entries:
        file.write(line + "\n")

# Append a new line
with open(filename, "a", encoding="utf-8") as file:
    file.write("Bonus: Reviewed Git workflow - 0.5h\n")

# Read and display file contents
print("--- Saved Study Log ---")
with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())