from decimal import Decimal


class Portfolio:

    def __init__(self, name):
        self.cash = Decimal(0)
        self.name = name

    def deposit(self, deposited_value):

        if deposited_value <= 0 or deposited_value.is_infinite():
            raise ValueError(
                f"Invalid amount: {deposited_value}. It must be a positive, finite number."
            )
        else:
            self.cash = self.cash + deposited_value

    def withdraw(self, withdrawal_value):

        if withdrawal_value <= 0 or withdrawal_value.is_infinite():
            raise ValueError(
                f"Invalid amount: {withdrawal_value}. It must be a positive, finite number."
            )
        elif withdrawal_value > self.cash:
            raise ValueError(
                f"Invalid amount: {withdrawal_value}. It can't exceed your cash amount {self.cash}.\n"
            )
        else:
            self.cash = self.cash - withdrawal_value
