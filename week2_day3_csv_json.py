# Week 2 - Day 3: Working with CSV and JSON files

import csv
import json

tasks = [
    {"day": "Day 1", "topic": "Comprehensions & modules", "hours": 2.0},
    {"day": "Day 2", "topic": "Text file I/O", "hours": 2.0},
    {"day": "Day 3", "topic": "CSV and JSON files", "hours": 2.5},
]

# Save as CSV
with open("week2_tasks.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["day", "topic", "hours"])
    writer.writeheader()
    writer.writerows(tasks)

# Save as JSON
with open("week2_tasks.json", "w", encoding="utf-8") as f:
    json.dump(tasks, f, indent=2)

# Load back from JSON
with open("week2_tasks.json", "r", encoding="utf-8") as f:
    loaded_tasks = json.load(f)

print(f"Loaded {len(loaded_tasks)} tasks from week2_tasks.json:")
for item in loaded_tasks:
    print(f"- {item['day']}: {item['topic']} ({item['hours']}h)")