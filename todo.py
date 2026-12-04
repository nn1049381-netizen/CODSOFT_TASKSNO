
tasks = []

def add_task():
    task = input("Enter your task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\n--- TO-DO LIST ---")
        for i, t in enumerate(tasks, 1):
            status = "Completed" if t["completed"] else "Pending"
            print(i, t["task"], "-", status)

def update_task():
    view_tasks()
    try:
        n = int(input("Enter task number: "))
        if 1 <= n <= len(tasks):
            tasks[n-1]["task"] = input("Enter new task: ")
            print("Task updated!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Enter a valid number!")

def delete_task():
    view_tasks()
    try:
        n = int(input("Enter task number: "))
        if 1 <= n <= len(tasks):
            tasks.pop(n-1)
            print("Task deleted!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Enter a valid number!")

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
