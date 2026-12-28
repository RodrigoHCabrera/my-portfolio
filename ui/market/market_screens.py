from domain.asset import Asset
from domain.portfolio import Portfolio
from ui.components import alert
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


def menu_market(context: AppContext, portfolio: Portfolio):

    aviso = ""

    while True:
        aviso = alert(aviso)

        for number, asset_name in enumerate(context.market.list_catalog(), start=1):
            print(f"{number}. {asset_name}")

        print("\n(press Enter to back)")

        try:
            asset = input("\nChoose an asset: ")

            asset = asset.strip().upper()

            if not asset:
                break

            asset = context.market.open_asset(asset)

            asset_info = format_asset(asset)

            print(asset_info)

            input("\n(press Enter to continue)")

        except ValueError as e:
            aviso = str(e)
