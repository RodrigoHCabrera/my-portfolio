from decimal import Decimal

from domain.utils import _validate_amount


class Asset:

    valid_types = ["crypto", "reit", "stock"]

    def __init__(self, name, asset_type, current_price):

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
