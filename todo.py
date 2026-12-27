tasks = []

def add_task():
    task = input("Enter your new task: ")
    tasks.append({"task": task, "completed": False})
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("\nYour to-do list is empty!")
    else:
        print("\n------ YOUR TO-DO LIST ------")
        for i, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}. {task['task']} - {status}")

def complete_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("\nEnter task number to complete: "))

            if 1 <= number <= len(tasks):
                tasks[number - 1]["completed"] = True
                print("Task marked as completed!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Please enter a valid number!")

def delete_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("\nEnter task number to delete: "))

            if 1 <= number <= len(tasks):
                removed = tasks.pop(number - 1)
                print(f"Task '{removed['task']}' deleted successfully!")
            else:
                print("Invalid task number!")

        except ValueError:
            print("Please enter a valid number!")

while True:

    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Thank you for using To-Do List Application!")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.")