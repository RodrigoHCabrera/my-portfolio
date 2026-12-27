import os

from domain.market import Market


def menu_market(market: Market):

    aviso = ""

    while True:
        os.system("clear")

        if aviso:
            print(aviso)
            aviso = ""

        for number, asset_name in enumerate(market.list_catalog(), start=1):
            print(f"{number}. {asset_name}")

        print("\n(press Enter to go back)")

        try:
            asset = input("\nChoose an asset: ")
            if not asset:
                break

            asset = asset.strip().upper()

            asset = market.open_asset(asset)

            print(asset.info())

            input("\n(press Enter to go continue)")

        except ValueError as e:
            aviso = str(e)
