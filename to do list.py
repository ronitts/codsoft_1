todo_list = []

def show_menu():
    print("\n--- To-Do List ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == '1':
        if not todo_list:
            print("No tasks yet!")
        else:
            for idx, task in enumerate(todo_list, 1):
                print(f"{idx}. {task}")

    elif choice == '2':
        task = input("Enter new task: ")
        todo_list.append(task)
        print("Task added!")

    elif choice == '3':
        if not todo_list:
            print("No tasks to remove!")
        else:
            for idx, task in enumerate(todo_list, 1):
                print(f"{idx}. {task}")
            try:
                remove_idx = int(input("Enter task number to remove: "))
                removed = todo_list.pop(remove_idx - 1)
                print(f"Removed: {removed}")
            except (ValueError, IndexError):
                print("Invalid task number!")

    elif choice == '4':
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again!")
