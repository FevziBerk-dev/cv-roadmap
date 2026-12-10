# Week 2 - Day 1: List comprehensions, f-strings, built-in modules

from datetime import date
import random

hours = [1.5, 2.0, 2.5, 0.5, 2.0, 3.0]

# List comprehension: filter days where 2+ hour goal was reached
goal_days = [h for h in hours if h >= 2.0]

today = date.today().strftime("%Y-%m-%d")
motivational_quotes = [
    "Consistency beats intensity.",
    "One commit a day keeps burnout away.",
    "Small progress is still progress.",
]

print(f"Date: {today}")
print(f"All study hours: {hours}")
print(f"Days meeting 2h goal: {len(goal_days)}/{len(hours)} ({goal_days})")
print(f"Quote of the day: {random.choice(motivational_quotes)}")