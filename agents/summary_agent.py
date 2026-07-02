import csv

from config import TASK_FILE
from config import EXPENSE_FILE

from models.task import Task
from utils.generators import pending_tasks


class SummaryAgent:

    def execute(self):

        rows = []
        expense_total = 0

        # ----- read tasks -----
        try:

            with open(TASK_FILE, "r") as file:

                reader = csv.reader(file)

                for row in reader:
                    if row:
                        rows.append(row)

        except FileNotFoundError:
            pass

        # ----- read expenses -----
        try:

            with open(EXPENSE_FILE, "r") as file:

                reader = csv.reader(file)

                for row in reader:
                    if row:
                        expense_total += float(row[1])

        except FileNotFoundError:
            pass

        # ----- print summary -----
        print("\n========== SUMMARY ==========")
        print("Total Tasks   :", len(rows))
        print("Total Expense :", expense_total)

        # ----- generator in action: show only pending tasks -----
        print("\nPending Tasks")

        for row in pending_tasks(rows):
            task = Task(row[0], row[1])
            print(" -", task)
