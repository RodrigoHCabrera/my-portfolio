from decimal import Decimal


class Portfolio:

    def __init__(self, name):
        self.cash = Decimal(0)
        self.name = name

    def deposit(self, deposit_value):

        if deposit_value <= 0 or deposit_value.is_infinite():
            raise ValueError(
                f"The value is not valid {deposit_value}, it cant be 0 or negative"
            )
        else:
            self.cash = self.cash + deposit_value
