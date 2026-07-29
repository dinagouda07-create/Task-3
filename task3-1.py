tasks = []
def show_menu():
    print("\n---LIGHTNING MCQUEEN'S TO-DO LIST---")
    print("Gotta get ready for the big race! Here's what is on the list:")
    print("1. Add a task")
    print("2. View my to-do list")  
    print("3. Remove a task")
    print("4. Mark a task as done")
    print("5. Exit")
 
def add_task():
    task = input("Enter a new task: ")
    tasks.append({"task": task, "done": False})
    print(f"Task '{task}' is added to the list!")
    
def view_tasks():

    if not tasks:
        print("No tasks yet!")
        return 
   
    print("\nYour tasks:")
    for i, task in enumerate(tasks, start=1):
         status = "✓" if task["done"] else "✗"
         print(f"{i}. [{status}] {task['task']}")

def remove_task():
    view_tasks()
    if not tasks:
        return
    try:
        i = int(input("Enter the number of the task to remove: ")) - 1
        if 0 <= i < len(tasks):
            removed_task = tasks.pop(i)
            print(f"Task '{removed_task['task']}' removed from the list!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def mark_done():
    view_tasks()
    if not tasks:
        return
    try:
            i = int(input("Enter the number of the task to mark as done: ")) - 1 
            if 0 <= i < len(tasks):
               tasks[i]["done"] = True
               print(f"Task '{tasks[i]['task']}' marked as done!")
            else:
                print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

print("Welcome Lightning!")
while True:
    show_menu()
    choice = input("Choose an option (1-5): ")
        
    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        remove_task()
    elif choice == '4':
        mark_done()
    elif choice == '5':
        print("Exiting the to-do list. Good luck in the race!")
        break