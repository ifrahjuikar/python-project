import csv
from config import EXPENSE_FILE
from utils.decorators import log


class ExpenseManager:

    @log
    def add_expense(self):

        item = input("Expense Name: ")

        try:

            amount = float(input("Amount: "))

            with open(EXPENSE_FILE, "a", newline="") as file:

                writer = csv.writer(file)

                writer.writerow([item, amount])

            print("Expense Added!")

        except ValueError:

            print("Invalid Amount!")

    @log
    def view_expenses(self):

        total = 0

        try:

            with open(EXPENSE_FILE, "r") as file:

                reader = csv.reader(file)

                print("\n------ EXPENSES ------")

                for row in reader:

                    if not row:
                        continue

                    print(row[0], "-", row[1])

                    total += float(row[1])

            print("\nTotal Expense =", total)

        except FileNotFoundError:

            print("Expense file not found.")
