from decimal import Decimal


class Asset:

    valid_types = ["crypto", "reit", "stock"]

    def _validate_amount(self, amount):
        if amount <= 0 or amount.is_infinite():
            raise ValueError(
                f"Invalid amount: {amount}. It must be a positive, finite number."
            )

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

        self._validate_amount(current_price)

        self.current_price = current_price

    def info(self):
        info_details = f"""
              Asset 
              name: {self.name}
              type: {self.asset_type}
              price: {self.current_price}
              """
        return info_details
