class Portfolio:

    def __init__(self, name):
        self.cash = 0
        self.name = name

    def deposit(self, deposit_value):

        self.deposit_value = deposit_value
        self.cash = self.cash + self.deposit_value
