class Expense:

    def __init__(self, name, amount):
        self.name = name
        self.amount = float(amount)

    def __str__(self):
        return f"{self.name} : {self.amount}"
