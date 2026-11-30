# Day 4: Control flow (if, for, while)

daily_hours = [2.0, 1.5, 2.5, 2.0, 1.0, 2.0]
total_hours = 0

print("--- Week 1 Study Hours ---")
for day, hours in enumerate(daily_hours, start=1):
    total_hours += hours
    if hours >= 2.0:
        status = "Goal reached"
    elif hours > 0:
        status = "Partial study"
    else:
        status = "Missed"
    print(f"Day {day}: {hours}h -> {status}")

print("Total study hours:", total_hours)

# Simple countdown using while loop
timer = 3
print("\nStarting next session in:")
while timer > 0:
    print(timer)
    timer -= 1
print("Go!")