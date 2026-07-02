# Generator: yields only the rows whose status is "Pending".
# Each "task" is a CSV row like ["Learn Python", "Pending"].
def pending_tasks(tasks):

    for task in tasks:

        if len(task) >= 2 and task[1].strip().lower() == "pending":

            yield task

tasks=[
   ("Study python", "pending"),
   ("Read book", "completed"),
   ("Exercise", "pending")

]

for task in pending_tasks(tasks):
    print(task)
