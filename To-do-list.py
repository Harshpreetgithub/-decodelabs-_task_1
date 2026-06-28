my_tasks = []

while True:
    print("\nTO DO LIST MENU")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Last Task")
    print("4. Exit\n")

    choice = input("Enter your choice: ")

    if choice in ["1","ADD TASK","add task"]:
        task = input("Enter task: ")
        my_tasks.append(task)
        print("Task added!")

    elif choice in ["2","VIEW TASK","view task"]:
        if len(my_tasks) == 0:
            print("No tasks yet.")
        else:
            print("\nTasks:")
            for i in range(len(my_tasks)):
                print(f"{i + 1}. {my_tasks[i]}")

    elif choice in ["3","DELETE TASK","delete task"]:
        if len(my_tasks) == 0:
            print("No tasks to delete.")
        else:
            print("Removed:", my_tasks.pop())

    elif choice in ["4","EXIT","exit"]:
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")