from datetime import datetime


def validate_task_title(title):
    if len(title) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title.strip()) < 3:
        raise ValueError("Title must be at least 3 characters long.")
    return True


def validate_task_description(description):
    if len(description) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description.strip()) < 5:
        raise ValueError("Description must be at least 5 characters long.")
    return True


def validate_due_date(due_date):
    if len(due_date) == 0:
        raise ValueError("Due date cannot be empty.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")
    return True
