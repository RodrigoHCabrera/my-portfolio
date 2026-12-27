import json
from domain.asset import Asset


class Market:

    def read_data(self):
        with open("data/market_assets.json", encoding="utf-8") as file:
            raw_assets = json.load(file)
        for item in raw_assets:
            asset = Asset(**item)
            self.catalog[item["name"]] = asset

    def __init__(self):
        self.catalog = {}

        self.read_data()

    def list_catalog(self):
        catalog_list_names = list(self.catalog)
        return catalog_list_names

    def open_asset(self, asset):

        if asset in self.catalog:
            return self.catalog[asset]
        else:
            raise ValueError(
                f"Error: The {asset} asset is not available in the catalog.\n"
            )
