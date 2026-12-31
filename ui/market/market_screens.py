from domain.asset import Asset
from domain.portfolio import Portfolio
from ui.components import alert, ask_number
from ui.context import AppContext


def format_asset(asset: Asset):
    asset = f"""Asset
--------------------------
name: {asset.name}
type: {asset.asset_type}
price: {asset.current_price}\n"""
    return asset


def menu_market(context: AppContext, portfolio: Portfolio):

    aviso = ""

    while True:
        aviso = alert(aviso)

        for number, asset_name in enumerate(context.market.list_catalog(), start=1):
            print(f"{number}. {asset_name}")

        print("\n(press Enter to go back)")

        try:
            asset = input("\nChoose an asset: ")

            asset = asset.strip().upper()

            if not asset:
                break

            asset = context.market.open_asset(asset)

            menu_asset(asset, portfolio)

        except ValueError as e:
            aviso = str(e)


def menu_asset(asset: Asset, portfolio: Portfolio):

    aviso = ""

    while True:

        aviso = alert(aviso)

        asset_info = format_asset(asset)

        print(asset_info)

        if asset.name in portfolio.positions:
            asset_position = portfolio.positions[asset.name]

            print(
                f"\nYour position: {asset_position.quantity} @ {asset_position.avg_price:.2f}"
            )

        print(f"Cash available: {portfolio.cash:.2f}")

        option = input("""
1.Buy
2.Back

Choose an option: """)

        match option:
            case "1":
                try:
                    quantity = ask_number(f"How much {asset.name} do you want to buy? ")
                    portfolio.buy(asset, quantity)

                    aviso = f"Bought {quantity} {asset.name}!\n"

                except ValueError as e:
                    aviso = str(e)
            case "2":
                break
            case _:
                aviso = "Choose a valid option, try again!\n"
