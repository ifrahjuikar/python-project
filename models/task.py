class Task:

    def __init__(self, title, status="Pending"): #constructor
        self.title = title
        self.status = status

    def is_pending(self):
        return self.status.strip().lower() == "pending"

    def __str__(self):
        return f"{self.title} ({self.status})"
