# Day 5: Lists, dictionaries, functions

def calculate_progress(tasks):
    completed = 0
    for task in tasks:
        if task["done"]:
            completed += 1
    return (completed / len(tasks)) * 100


def show_report(student_name, tasks):
    percent = calculate_progress(tasks)
    print(f"Student: {student_name}")
    for task in tasks:
        mark = "[x]" if task["done"] else "[ ]"
        print(f"  {mark} {task['name']}")
    print(f"Week 1 Progress: {percent:.0f}%")


week1_tasks = [
    {"name": "Day 1 - Python basics", "done": True},
    {"name": "Day 2 - Git basics", "done": True},
    {"name": "Day 3 - Operators & input", "done": True},
    {"name": "Day 4 - Control flow", "done": True},
    {"name": "Day 5 - Lists, dicts, functions", "done": True},
    {"name": "Day 6 - Mini project & quiz", "done": True},
]

show_report("Fevzi", week1_tasks)