from managers.expense_manager import ExpenseManager


class ExpenseAgent:

    def __init__(self):
        self.manager = ExpenseManager()

    def execute(self):

        print("\n----- Expense Agent -----")

        print("1. Add Expense")
        print("2. View Expenses")

        choice = input("Enter Choice: ")

        if choice == "1":
            self.manager.add_expense()

        elif choice == "2":
            self.manager.view_expenses()

        else:
            print("Invalid Choice")
