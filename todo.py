import sys
import json
import os

# Name of the file where tasks are saved
DATA_FILE = "tasks.json"

def load_tasks():
    """Reads tasks from the local JSON file. Returns empty list if missing."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    """Saves current tasks back into the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

def add_task(title):
    """Appends a new task marked incomplete."""
    tasks = load_tasks()
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f'Added: "{title}"')

def list_tasks():
    """Prints all stored tasks with completion status."""
    tasks = load_tasks()
    if not tasks:
        print("Your todo list is empty.")
        return

    print("\n--- Your Todo List ---")
    for index, task in enumerate(tasks, start=1):
        status = "[X]" if task["done"] else "[ ]"
        print(f"{index}. {status} {task['title']}")
    print()

def complete_task(task_number):
    """Marks a task as done using its 1-based display index."""
    tasks = load_tasks()
    if 1 <= task_number <= len(tasks):
        tasks[task_number - 1]["done"] = True
        save_tasks(tasks)
        print(f"Task #{task_number} marked as complete!")
    else:
        print(f"Error: Task #{task_number} does not exist.")

def delete_task(task_number):
    """Deletes a task using its 1-based display index."""
    tasks = load_tasks()
    if 1 <= task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        save_tasks(tasks)
        print(f'Deleted: "{removed["title"]}"')
    else:
        print(f"Error: Task #{task_number} does not exist.")

def show_help():
    """Displays usage instructions."""
    print("Usage:")
    print('  python todo.py add "Buy groceries"   - Add a new task')
    print('  python todo.py list                  - View all tasks')
    print('  python todo.py done     - Mark a task complete')
    print('  python todo.py delete   - Remove a task')

def main():
    if len(sys.argv) < 2:
        show_help()
        return

    action = sys.argv[1].lower()

    if action == "add":
        if len(sys.argv) < 3:
            print('Error: Missing task title. Example: python todo.py add "Read book"')
            return
        title = " ".join(sys.argv[2:])
        add_task(title)
    elif action == "list":
        list_tasks()
    elif action in ("done", "complete"):
        if len(sys.argv) < 3 or not sys.argv[2].isdigit():
            print("Error: Please provide a valid task number.")
            return
        complete_task(int(sys.argv[2]))
    elif action in ("delete", "remove"):
        if len(sys.argv) < 3 or not sys.argv[2].isdigit():
            print("Error: Please provide a valid task number.")
            return
        delete_task(int(sys.argv[2]))
    else:
        print(f"Unknown command: {action}")
        show_help()

if __name__ == "__main__":
    main()