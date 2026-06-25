import requests
BASE_URL = "http://127.0.0.1:8000"

while True:
    print("\n===== Task Manager CLI =====")
    print("1. Show All Tasks")
    print("2. Show Task By ID")
    print("3. Add Task")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        response = requests.get(f"{BASE_URL}/tasks")
        print(response.json())

    elif choice == "2":
        task_id = input("Enter Task ID: ")
        response = requests.get(f"{BASE_URL}/tasks/{task_id}")
        print(response.json())

    elif choice == "3":
        title = input("Title: ")
        description = input("Description: ")

        data = {"title": title,"description": description}

        response = requests.post(f"{BASE_URL}/tasks",json=data)
        print(response.json())

    elif choice == "4":
        task_id = input("Task ID: ")
        title = input("New Title: ")
        description = input("New Description: ")
        completed = input("Completed? (true/false): ")

        data = {
            "title": title,
            "description": description,
            "is_completed": completed.lower() == "true"}

        response = requests.put(f"{BASE_URL}/tasks/{task_id}",json=data)
        print(response.json())

    elif choice == "5":
        task_id = input("Task ID: ")
        response = requests.delete(f"{BASE_URL}/tasks/{task_id}")

        if response.status_code == 204:
            print("Task deleted successfully")
        else:
            print(response.json())

    elif choice == "6":
        print("Good Bye")
        break

    else:
        print("Invalid Choice")