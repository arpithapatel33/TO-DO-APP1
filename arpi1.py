tasks = []

while True:
    print("\nTasks:", tasks)
    print("1. Add  2. Done  3. Delete  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)

    elif choice == "2":
        num = int(input("Task number to mark done: "))
        tasks[num-1] = tasks[num-1] + " ✔️"

    elif choice == "3":
        num = int(input("Task number to delete: "))
        tasks.pop(num-1)

    elif choice == "4":
        break

    else:
        print("Invalid choice!")
