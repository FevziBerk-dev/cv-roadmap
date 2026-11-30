# Day 6: Week 1 Mini Project - Personal Study & Quiz CLI

def run_quiz():
    questions = [
        ("1. What function gets text input from the user?: ", "input"),
        ("2. What function converts a string to an integer?: ", "int"),
        ("3. Which Git command saves staged changes with a message?: ", "git commit"),
    ]
    score = 0
    print("\n--- Week 1 Quiz ---")
    for question, correct_answer in questions:
        answer = input(question).strip().lower()
        if answer == correct_answer:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {correct_answer}")
    print(f"Final Score: {score}/{len(questions)}")


def main():
    print("=== CV Roadmap: Week 1 Tracker ===")
    topics = ["Python Basics", "Git & GitHub", "Control Flow", "Functions"]

    while True:
        print("\n[1] Show completed topics  [2] Add a topic  [3] Take Week 1 Quiz  [4] Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            for i, topic in enumerate(topics, start=1):
                print(f"{i}. {topic}")
        elif choice == "2":
            new_topic = input("Enter new topic: ").strip()
            topics.append(new_topic)
            print("Added:", new_topic)
        elif choice == "3":
            run_quiz()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


main()