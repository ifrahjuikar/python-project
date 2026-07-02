# AI Productivity Assistant

A small, beginner-friendly command-line app that demonstrates almost every core
Python concept in one runnable project: functions, classes, modules, packages,
file handling, decorators, generators, exception handling, threading,
multiprocessing, and pandas.

The "AI agent" workflow is intentionally simple: a **RouterAgent** receives the
user's menu choice and forwards it to the right specialist agent.

## Project structure

```
ai_productivity_assistant/
├── main.py                  # Menu loop, threads, process
├── config.py                # File paths
├── requirements.txt
├── models/                  # Plain data classes (OOP)
│   ├── task.py
│   └── expense.py
├── utils/
│   ├── decorators.py        # @log decorator
│   └── generators.py        # pending_tasks() generator (yield)
├── managers/                # Program logic + file I/O
│   ├── task_manager.py
│   ├── expense_manager.py
│   └── analytics_manager.py # pandas
├── agents/
│   ├── router_agent.py      # decides which agent runs
│   ├── task_agent.py
│   ├── expense_agent.py
│   └── summary_agent.py
└── data/
    ├── tasks.csv
    └── expenses.csv
```

## Workflow

```
User -> RouterAgent -> (TaskAgent | ExpenseAgent | SummaryAgent | Analytics)
                                  -> Managers -> CSV files
```

## How to run

```bash
pip install -r requirements.txt
python main.py
```

Then pick options from the menu:

1. Task Agent (add / view tasks)
2. Expense Agent (add / view expenses)
3. Summary (totals + pending tasks via a generator)
4. Analytics (pandas head + value_counts)
5. View tasks & expenses using **threads**
6. Generate report using a **process**
7. Exit

## Concepts and where to find them

| Concept            | Where                                   |
|--------------------|-----------------------------------------|
| Variables / I/O    | everywhere, `main.py` menu              |
| Functions          | every file                              |
| Classes / Objects  | `models/`, `managers/`, `agents/`       |
| Modules & Packages | the folder layout + `__init__.py` files |
| File handling, CSV | managers                                |
| Context manager    | `with open(...)`                        |
| Exception handling | `try / except` in managers, summary     |
| Decorator          | `@log` in `utils/decorators.py`         |
| Generator          | `pending_tasks()` in `utils/generators.py` (used by `SummaryAgent`) |
| Pandas             | `managers/analytics_manager.py`         |
| Multithreading     | `main.py` option 5                      |
| Multiprocessing    | `main.py` option 6                      |

## Note on the multiprocessing guard

`main.py` runs the menu inside `if __name__ == "__main__":`. This is **required**
for `multiprocessing.Process` to work on macOS and Windows — those platforms
re-import the main module when starting a child process, and without the guard
the menu loop would run again inside every new process.
