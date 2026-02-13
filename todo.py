import json
import os

tasks = []

def load_tasks():
    global tasks
    if os.path.exists("tasks.json"):
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
        print("Welcome")
    else:
        print("No tasks available")

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

def add_tasks():
    task_name = input("Enter task: ").strip().title()
    task_item = {"task": task_name, "status": "Pending"}

    tasks.append(task_item)
    save_tasks()
    print("Task successfully added!")

def view_tasks():
    print("\n---YOUR TASK LIST---")
    if not tasks:
        print("No tasks added yet")
    else:
        for index, task in enumerate(tasks, start=1):
            name = task["task"]
            status = task["status"]

            print(f"{index}. {name}[{status}]")

def update_tasks():
    view_tasks()
    try:
        task_number = int(input("Which task is completed?: "))
        index = task_number - 1
        if 0 <= index < len(tasks):
            tasks[index]["status"] = "Done"
            save_tasks()
            print("Task marked as done!")
        else:
            print("Number doesn't exist")
    except ValueError:
        print("Invalid number")

def delete_tasks():
    view_tasks()
    try:
        task_number = int(input("Which task do you want to delete?: "))
        index = task_number - 1
        if 0<= index < len(tasks):
            tasks.pop(index)
            save_tasks()
            print("Task deleted successfully")
        else:
            print("Number doesn't exist")
    except ValueError:
        print("Invalid number")


load_tasks()

while True:
    print("\n---MENU---")
    print("1. Add tasks")
    print("2. View tasks")
    print("3. Update tasks")
    print("4. Delete tasks")
    print("5. Save and exit")

    choice = input("Pick an option: ")

    if choice == "1":
        add_tasks()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_tasks()
    elif choice == "4":
        delete_tasks()
    elif choice == "5":
        save_tasks()
        print("Tasks saved, Farewell")
        break
    else:
        print("Invalid choice. Pick option 1-5: ")