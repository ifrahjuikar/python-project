from managers.task_manager import TaskManager


class TaskAgent:

    def __init__(self):
        self.manager = TaskManager()

    def execute(self):

        print("\n----- Task Agent -----")

        print("1. Add Task")
        print("2. View Tasks")

        choice = input("Enter Choice: ")

        if choice == "1":
            self.manager.add_task()

        elif choice == "2":
            self.manager.view_tasks()

        else:
            print("Invalid Choice")
