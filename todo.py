# ===========================
# Simple To-Do App in Python
# ===========================

# STEP 1: Create storage for tasks
tasks = []

# STEP 2: Keep the app running with an infinite loop
while True:

    # STEP 3: Show the menu
    print("\n--- TO DO APP ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    # STEP 4: Take user input
    choice = input("Enter your choice (1-4): ")

    # STEP 5: Handle Choice 1 → Add Task
    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    # STEP 6: Handle Choice 2 → View Tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    # STEP 7: Handle Choice 3 → Delete Task
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            delete_task = int(input("Enter task number to delete: "))

            if delete_task > 0 and delete_task <= len(tasks):
                removed = tasks.pop(delete_task - 1)
                print(f"Removed task: {removed}")
            else:
                print("Invalid task number. Please try again.")

    # STEP 8: Handle Choice 4 → Exit
    elif choice == "4":
        print("Exiting To-Do App. Goodbye!")
        break

    # STEP 9: Handle invalid input
    else:
        print("Invalid choice. Please select 1-4.")
