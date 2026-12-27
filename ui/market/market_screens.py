import os

from domain.asset import Asset
from ui.context import AppContext


def format_asset(asset: Asset):
    asset = f"""
Asset
--------------------------
name: {asset.name}
type: {asset.asset_type}
price: {asset.current_price}
"""
    return asset


def menu_market(context: AppContext):

    aviso = ""

    while True:
        os.system("clear")

        if aviso:
            print(aviso)
            aviso = ""

        for number, asset_name in enumerate(context.market.list_catalog(), start=1):
            print(f"{number}. {asset_name}")

        print("\n(press Enter to go back)")

        try:
            asset = input("\nChoose an asset: ")
            if not asset:
                break

            asset = asset.strip().upper()

            asset = context.market.open_asset(asset)

            asset_info = format_asset(asset)

            print(asset_info)

            input("\n(press Enter to continue)")

        except ValueError as e:
            aviso = str(e)
