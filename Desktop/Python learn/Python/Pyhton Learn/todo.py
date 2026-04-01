def main():
    tasks = []  # List to store tasks
    
    while True:
        print("\n--- TASK MENU ---")
        print("1 → Add task")
        print("2 → View tasks")
        print("3 → Exit")
        
        choice = input("Select an option (1-3): ")
        
        if choice == '1':
            new_task = input("Enter the task description: ")
            tasks.append(new_task)
            print("Task added successfully!")
            
        elif choice == '2':
            print("\nYOUR TASKS:")
            if not tasks:
                print("Your list is currently empty.")
            else:
                # Print all tasks nicely with numbers
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
                    
        elif choice == '3':
            print("Goodbye!")
            break  # Stops the loop
            
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()