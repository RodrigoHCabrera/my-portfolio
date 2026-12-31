from decimal import Decimal

from domain.asset import Asset
from domain.position import Position
from domain.utils import _validate_amount


class Portfolio:

    def __init__(self, name):
        self.cash = Decimal(0)
        self.name = name
        self.positions: dict[str, Position] = {}

    def deposit(self, deposited_value):
        _validate_amount(deposited_value)
        self.cash = self.cash + deposited_value

    def withdraw(self, withdrawal_value):

        _validate_amount(withdrawal_value)
        if withdrawal_value > self.cash:
            raise ValueError(
                f"Not enough cash: you tried to withdraw {withdrawal_value} and you have {self.cash}.\n"
            )

        self.cash = self.cash - withdrawal_value

    def buy(self, asset: Asset, quantity):
        current_price = asset.current_price
        _validate_amount(quantity)

        asset.validate_quantity(quantity)

        total_cost = quantity * current_price

        if total_cost > self.cash:
            raise ValueError(
                f"Not enough cash: this purchase costs {total_cost} and you have {self.cash}.\n"
            )

        self.cash = self.cash - total_cost

        if asset.name not in self.positions:
            self.positions[asset.name] = Position(asset)

        position = self.positions[asset.name]
        position.add_position(quantity, current_price)
