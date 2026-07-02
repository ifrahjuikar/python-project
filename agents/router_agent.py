from agents.task_agent import TaskAgent
from agents.expense_agent import ExpenseAgent
from agents.summary_agent import SummaryAgent

# from managers.analytics_manager import AnalyticsManager


class RouterAgent:

    def route(self, choice):

        if choice == "1":

            TaskAgent().execute()

        elif choice == "2":

            ExpenseAgent().execute()

        elif choice == "3":

            SummaryAgent().execute()

        # elif choice == "4":

        #     AnalyticsManager().show_analytics()

        else:

            print("Invalid Choice")
