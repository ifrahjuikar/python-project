'''
1. add task
2. view task
'''


import csv #csv
from config import TASK_FILE
from utils.decorators import log


class TaskManager:

    @log
    def add_task(self):

        title = input("Enter Task: ")

        status = input("Status (Pending/Completed): ")

        with open(TASK_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([title, status])

        print("Task Added Successfully!")

    @log
    def view_tasks(self):

        try:

            with open(TASK_FILE, "r") as file:

                reader = csv.reader(file)

                print("\n------ TASKS ------")

                for row in reader:
                    if row:
                        print(row[0], "-", row[1])

        except FileNotFoundError:

            print("Task file not found.")
