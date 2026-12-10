# Week 2 - Day 4: Error handling (try, except, else, finally)

def get_valid_hours():
    while True:
        raw = input("Enter study hours for today (e.g. 2.5): ").strip()
        try:
            hours = float(raw)
            if hours < 0:
                print("Hours cannot be negative. Try again.")
                continue
        except ValueError:
            print("Invalid input! Please enter a valid number.")
        else:
            return hours
        finally:
            print("Input check finished.")


study_hours = get_valid_hours()
print(f"Recorded: {study_hours} hours.")