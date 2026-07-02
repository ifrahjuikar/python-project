# import pandas as pd

# from config import TASK_FILE


# class AnalyticsManager:

#     def show_analytics(self):

#         try:

#             df = pd.read_csv(
#                 TASK_FILE,
#                 names=["Task", "Status"]
#             )

#             print("\nFirst Five Records\n")

#             print(df.head())

#             print("\nPending / Completed Count\n")

#             print(df["Status"].value_counts())

#         except Exception as e:

#             print(e)
