tasks = []

def menu():

    def add_task():
        task = input("Enter the task: ")

        tasks.append({
            "Task": task,
            "status": "pending"
        })

        print("New Task Added Successfully")

    def view_task():
        for i in tasks:
            print(i)

    while True:
        print("\n*** Main Menu ***")
        print("1. Add a New Task")
        print("2. View All Task")
        print("3. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_task()

        elif choice == 2:
            view_task()

        elif choice == 3:
            print("Exiting application")
            break

        else:
            print("Invalid choice!")

menu()