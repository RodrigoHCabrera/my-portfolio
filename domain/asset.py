from decimal import Decimal

from domain.utils import _validate_amount


class Asset:

    valid_types = ["crypto", "reit", "stock"]

    def __init__(self, name, asset_type, current_price, fractional):

        self.name = name

        asset_type = asset_type.lower()

        if asset_type in self.valid_types:
            self.asset_type = asset_type
        else:
            raise ValueError(
                f"Your asset type is not valid {asset_type}, choose a valid one {self.valid_types}"
            )

        current_price = Decimal(current_price)

        _validate_amount(current_price)

        self.current_price = current_price

        if isinstance(fractional, bool):
            self.fractional = fractional
        else:
            raise ValueError(
                f"Invalid fractional value: {fractional}. It must be true or false."
            )

    def validate_quantity(self, quantity):
        int_q = quantity.to_integral_value()

        q_isint = int_q == quantity

        if not self.fractional and not q_isint:
            raise ValueError(
                f"{self.name} only accepts whole quantities. Enter a whole number.\n"
            )
