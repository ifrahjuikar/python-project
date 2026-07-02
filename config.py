import os

# Folder where this config.py lives = project root
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) # 
print(BASE_DIR)

DATA_DIR = os.path.join(BASE_DIR, "data") # basedir/data
print(DATA_DIR)

# Data files (absolute paths, so the app runs from any folder)
TASK_FILE = os.path.join(DATA_DIR, "tasks.csv") # data/tasks.csv
print(TASK_FILE)
EXPENSE_FILE = os.path.join(DATA_DIR, "expenses.csv") # data/expenses.txt
print(EXPENSE_FILE)
