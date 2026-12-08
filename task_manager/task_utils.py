from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(error)
        return

    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    })
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if 1 <= index <= len(tasks):
        tasks[index - 1]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index.")


def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task["completed"]]
    if len(pending) == 0:
        print("No pending tasks.")
        return
    for number, task in enumerate(pending, start=1):
        print(f"{number}. {task['title']} - {task['description']} (Due: {task['due_date']})")


def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    completed = len([task for task in tasks if task["completed"]])
    return completed / len(tasks) * 100