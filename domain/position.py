from decimal import Decimal

from domain.asset import Asset
from domain.utils import _validate_amount


class Position:
    def __init__(self, asset: Asset):
        self.asset = asset
        self.quantity = Decimal(0)
        self.avg_price = Decimal(0)

    def add_position(self, quantity, price):

        _validate_amount(quantity)
        _validate_amount(price)

        total_cost = self.quantity * self.avg_price
        total_cost = total_cost + quantity * price
        self.quantity = self.quantity + quantity
        self.avg_price = total_cost / self.quantity
