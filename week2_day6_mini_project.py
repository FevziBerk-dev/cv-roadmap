# Week 2 - Day 6: Mini Project - Persistent Study Tracker & Quiz (JSON + Error Handling)

import json
import os

DATA_FILE = "study_progress.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {
            "topics": ["Python Basics", "Git & GitHub", "File I/O", "Error Handling"],
            "total_hours": 12.0,
        }
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Warning: Save file was corrupted. Starting fresh.")
        return {"topics": [], "total_hours": 0.0}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def run_quiz():
    questions = [
        ("1. Which keyword automatically closes a file after opening it?: ", "with"),
        ("2. Which block catches runtime errors in Python?: ", "except"),
        ("3. Which built-in module saves dictionaries to a .json file?: ", "json"),
    ]
    score = 0
    print("\n--- Week 2 Quiz ---")
    for q, ans in questions:
        user_ans = input(q).strip().lower()
        if user_ans == ans:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {ans}")
    print(f"Final Score: {score}/{len(questions)}")


def main():
    data = load_data()
    print("=== CV Roadmap: Week 2 Study Tracker (Auto-Save Enabled) ===")

    while True:
        print("\n[1] Show topics & hours  [2] Add topic  [3] Log study hours  [4] Take Week 2 Quiz  [5] Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            print(f"\nTotal Study Hours: {data['total_hours']}h")
            for i, topic in enumerate(data["topics"], start=1):
                print(f"  {i}. {topic}")
        elif choice == "2":
            new_topic = input("Enter new topic: ").strip()
            if new_topic:
                data["topics"].append(new_topic)
                save_data(data)
                print(f"Saved topic: {new_topic}")
            else:
                print("Topic cannot be empty.")
        elif choice == "3":
            try:
                hrs = float(input("Hours to add: ").strip())
                if hrs <= 0:
                    print("Please enter a positive number.")
                else:
                    data["total_hours"] += hrs
                    save_data(data)
                    print(f"Updated total hours: {data['total_hours']}h (saved to {DATA_FILE})")
            except ValueError:
                print("Invalid number! Please enter digits like 1.5 or 2.")
        elif choice == "4":
            run_quiz()
        elif choice == "5":
            save_data(data)
            print("All progress saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


main()