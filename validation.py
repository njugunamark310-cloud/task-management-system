
from datetime import datetime


def validate_task_title(title):
    if not title:
        return False

    if len(title.strip()) <3:
        return False

    return True


def validate_task_description(description):
    if not description:
        return False

    if len(description.strip()) <5:
        return False

    return True


def validate_due_date(due_date):
    try:
        date_object = datetime.strptime(due_date, "%Y-%m-%d")

        if date_object.date() < datetime.today().date():
            return False

        return True

    except ValueError:
        return False
        

    