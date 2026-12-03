
tasks = []

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Mark task done")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})

    elif choice == "2":
        for i, task in enumerate(tasks, start=1):
            status = "Done" if task["done"] else "Pending"
            print(i, task["task"], status)

    elif choice == "3":
        index = int(input("Task number: ")) - 1

        if 0 <= index < len(tasks):
            tasks.pop(index)
        else:
            print("Invalid task number")

    elif choice == "4":
        index = int(input("Task number: ")) - 1

        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
        else:
            print("Invalid task number")

    elif choice == "5":
        break

    else:
        print("Invalid choice")
