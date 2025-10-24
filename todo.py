import sys
import json

class Todo:
    def __init__(self):
        self.tasks = []
        self.history = []
        self.load_tasks()

    def add_task(self):
        task_prompt = input("Enter Task Description: ").strip().title()
        self.tasks.append({"Task": task_prompt, "Mark":"Uncompleted"})
        print("Task Successfully Added")
        self.save_task()

    def view_task(self):
        if not self.tasks:
            print("No available task")
        else:
            print("\nYour Task:")
            print("------------------------------------")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}, {task["Task"]} - {task["Mark"]}")

    def update_task(self):
        if not self.tasks:
            print("No tasks available to update")
            return
        self.view_task()
        task_prompt = input("Enter Task Description: ").strip().title()
        for task in self.tasks:
            if task["Task"] == task_prompt and task["Mark"] == "Uncompleted":
                ask = input("Do you want to update task? Y/N: ").upper()
                if ask == "Y":
                    task["Mark"] = "Completed"
                    self.history.append({"Task": task["Task"], "Mark": task["Mark"]})
                    self.tasks.remove(task)
                    print("Task successfully updated")
                    break
                else:
                    print("Task Not Updated!")
                    break
    
    def view_task_history(self):
        if not self.history:
            print("Your history is Empty")
        else:
            for task in self.history:
                print(task)

    def save_task(self):
        with open("task.json", "w") as file:
            json.dump(self.tasks, file)
    
    def load_tasks(self):
        try:
            with open("task.json", "r") as file:
                self.tasks = json.load(file)
        except FileNotFoundError:
            self.tasks = []
    



def main():
    print("This is the menu:")
    print("------------------")
    print(1, "Add Task")
    print(2, "View Task")
    print(3, "Update Task")
    print(4, "View Task History")
    print(5, "Exit")
    inst = Todo()
    while True:
        try:
            choice = int(input("Enter Your Choice Number: "))
        except (ValueError, UnboundLocalError):
            print("Invalid Choice!")
        else:
            if choice == 1:
                inst.add_task()
            elif choice == 2:
                inst.view_task()
            elif choice == 3:
                inst.update_task()
            elif choice == 4:
                inst.view_task_history()
            elif choice == 5:
                sys.exit("Bye For Now")
            else:
                print("Invalid Choice")

if __name__ == "__main__":
    main()