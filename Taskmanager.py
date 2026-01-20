# Student Task Manager for Eyosias
tasks = []

def show_menu():
    print("\n--- EYOSIAS' TASK MANAGER ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Exit")

while True:
    show_menu()
    choice = input("Choose an option (1-3): ")

    if choice == "1":
        print("\nYOUR TO-DO LIST:")
        if not tasks:
            print("Your list is empty!")
        else:
            for index, t in enumerate(tasks, start=1):
                print(f"{index}. {t}")

    elif choice == "2":
        new_task = input("Enter the task description: ")
        tasks.append(new_task)
        print("Task added successfully!")

    elif choice == "3":
        print("Good luck with your studies, Eyosias! Goodbye.")
        break
    else:
        print("Invalid choice, please try again.")