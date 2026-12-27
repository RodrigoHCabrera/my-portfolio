from decimal import Decimal

from domain.utils import _validate_amount


class Portfolio:

    def __init__(self, name):
        self.cash = Decimal(0)
        self.name = name

    def deposit(self, deposited_value):
        _validate_amount(deposited_value)
        self.cash = self.cash + deposited_value

    def withdraw(self, withdrawal_value):

        _validate_amount(withdrawal_value)
        if withdrawal_value > self.cash:
            raise ValueError(
                f"Invalid amount: {withdrawal_value}. It can't exceed your cash amount {self.cash}.\n"
            )

        self.cash = self.cash - withdrawal_value
