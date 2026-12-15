from datetime import datetime


def validate_task_title(title):
    """Return True if title is a non-empty string (after stripping), else False."""
    if not isinstance(title, str):
        return False
    if len(title.strip()) == 0:
        return False
    if len(title) > 100:
        return False
    return True


def validate_task_description(description):
    """Return True if description is a string and not too long, else False."""
    if not isinstance(description, str):
        return False
    if len(description) > 500:
        return False
    return True


def validate_due_date(due_date):
    """Return True if due_date parses as YYYY-MM-DD, else False."""
    if not isinstance(due_date, str):
        return False
    if len(due_date.strip()) == 0:
        return False
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False
