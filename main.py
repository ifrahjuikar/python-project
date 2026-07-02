from agents.router_agent import RouterAgent
from managers.task_manager import TaskManager
from managers.expense_manager import ExpenseManager

from threading import Thread
from multiprocessing import Process


router = RouterAgent()


# ---------- Thread Functions ----------

def load_tasks():
    TaskManager().view_tasks()


def load_expenses():
    ExpenseManager().view_expenses()


# ---------- Process Function ----------

def report():

    print("\nGenerating Report...\n")

    router.route("3")


# ---------- Main Menu ----------

def main():

    while True:

        print("\n========== AI Productivity Assistant ==========")

        print("1. Task Agent")
        print("2. Expense Agent")
        print("3. Summary")
        print("4. Analytics (Pandas)")
        print("5. View Tasks & Expenses (Threads)")
        print("6. Generate Report (Process)")
        print("7. Exit")

        choice = input("Enter Choice : ")

        if choice in ["1", "2", "3", "4"]:

            router.route(choice)

        elif choice == "5":

            t1 = Thread(target=load_tasks)
            t2 = Thread(target=load_expenses)

            t1.start()
            t2.start()

            t1.join()
            t2.join()

        elif choice == "6":

            p = Process(target=report)

            p.start()

            p.join()

        elif choice == "7":

            print("Thank You!")

            break

        else:

            print("Invalid Choice")


# This guard is REQUIRED for multiprocessing to work on macOS / Windows.
if __name__ == "__main__":
    main()
