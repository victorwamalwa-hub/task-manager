from datetime import datetime

# Import validation functions (works whether run as package or directly)
try:
    from task_manager.validation import (
        validate_task_title, validate_task_description, validate_due_date,
    )
except ImportError:
    from validation import (
        validate_task_title, validate_task_description, validate_due_date,
    )

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Invalid task title.")
        return
    if not validate_task_description(description):
        print("Invalid task description.")
        return
    if not validate_due_date(due_date):
        print("Invalid due date. Use YYYY-MM-DD.")
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int):
        print("Invalid task index.")
        return
    if index < 0 or index >= len(tasks):
        print("Invalid task index.")
        return
    tasks[index]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [t for t in tasks if not t.get("completed", False)]
    if len(pending) == 0:
        print("No working currently")
        return
    for task in pending:
        print(f"- {task['title']} (due {task['due_date']}): {task['description']}")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        progress = 0.0
    else:
        completed = sum(1 for t in tasks if t.get("completed", False))
        progress = (completed / len(tasks)) * 100
    return progress
