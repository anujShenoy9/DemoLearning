tasks = []
while True:
    print("***Choose Any One***\n1. Add \n2. View\n3. Remove\n4. Quit")
    choice = int(input("Enter Your Number: "))

    if choice == 1:
        task = input("Enter Your Task: ")
        tasks.append(task)
        print("Added")

    elif choice == 2:
        if len(tasks) == 0:
            print("No found")
        else:
            for i in range(len(tasks)):
                print(i + 1, tasks[i])

    elif choice == 3:
        try:
            num = int(input("Task number to remove: "))
            removed = tasks.pop(num - 1)
            print(f"Removed: {removed}")
        except (ValueError, IndexError):
            print("Invalid number.")

    elif choice == 4:
        break

    else:
        print("Enter Valid Option")