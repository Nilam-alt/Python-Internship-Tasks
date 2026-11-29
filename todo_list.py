
# To-Do List CLI App
# This program allows users to add, view, and remove tasks.

# Create an empty list to store tasks
tasks = []

# Function to save tasks in a text file
def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


# Function to load tasks from the file
def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass


# Function to add a new task
def add_task():
    task = input("Enter a task: ")

    if task.strip():
        tasks.append(task)
        save_tasks()
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")


# Function to view all tasks
def view_tasks():
    if len(tasks) == 0:
        print("\nYour to-do list is empty.")
    else:
        print("\n===== Your To-Do List =====")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


# Function to remove a task
def remove_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("Enter task number to remove: "))

            if 1 <= number <= len(tasks):
                removed_task = tasks.pop(number - 1)
                save_tasks()
                print(f"'{removed_task}' removed successfully!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")


# Load previously saved tasks
load_tasks()

# Main program loop
while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        remove_task()

    elif choice == "4":
        print("Thank you for using To-Do List App!")
        break

    else:
        print("Invalid choice! Please select between 1 and 4.")
