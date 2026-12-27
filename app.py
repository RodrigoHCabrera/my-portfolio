import os
from domain.market import Market
from domain.portfolio import Portfolio
from decimal import Decimal, InvalidOperation

from domain.portfolio_repository import PortfolioRepository

aviso = ""
portfolios = PortfolioRepository()
market = Market()


def create_portfolio():

    os.system("clear")

    portfolio_name = input("Write a name for your portfolio: ")

    try:
        portfolios.create_portfolio(portfolio_name=portfolio_name)
        return "Portfolio created successfully!"

    except ValueError as e:
        return str(e)


def menu_market():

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


def menu_portfolio(portfolio: Portfolio):

    aviso = ""

    while True:
        os.system("clear")

        if aviso:
            print(aviso)
            aviso = ""

        print(f"Portfolio: {portfolio.name}")
        print(f"Cash: {portfolio.cash}")

        option = input("""
1.Deposit cash
2.Withdraw cash
3.Market
4.Back

Choose an option: """)

        match option:
            case "1":
                os.system("clear")

                cash_deposited = input("Enter the quantity: ")

                try:
                    cash_deposited = Decimal(cash_deposited)
                    portfolio.deposit(cash_deposited)

                except ValueError as e:
                    aviso = str(e)
                except InvalidOperation:
                    aviso = "Enter a valid number (use . for decimals!)"
            case "2":
                os.system("clear")

                cash_withdrawn = input("Enter the quantity: ")

                try:
                    cash_withdrawn = Decimal(cash_withdrawn)
                    portfolio.withdraw(cash_withdrawn)

                except ValueError as e:
                    aviso = str(e)
                except InvalidOperation:
                    aviso = "Enter a valid number (use . for decimals!)"

            case "3":
                menu_market()

            case "4":
                break
            case _:
                aviso = "\nChoose a valid option, try again!"


def open_portfolio():

    aviso = ""

    while True:
        os.system("clear")

        if aviso:
            print(aviso)
            aviso = ""

        portfolio_name_list = portfolios.list_portfolios()
        if not portfolio_name_list:
            return "No portfolios yet. Create one first!"
        for number, portfolio_name in enumerate(portfolio_name_list, start=1):
            print(f"{number}. {portfolio_name}")

        print("\n(press Enter to go back)")

        portfolio_name = input("\nChoose a portfolio: ")

        if not portfolio_name:
            break

        try:
            portfolio = portfolios.open_portfolio(portfolio_name=portfolio_name)
            menu_portfolio(portfolio)
        except ValueError as e:
            aviso = str(e)


# Main Menu
while True:
    os.system("clear")

    if aviso:
        print(aviso)
        aviso = ""

    option = input("""
Welcome to your portfolio manager
1.Create portfolio
2.Open portfolio
3.Exit

Choose an option: """)

    match option:
        case "1":
            aviso = create_portfolio()
        case "2":
            aviso = open_portfolio()
        case "3":
            break
        case _:
            aviso = "\nChoose a valid option, try again!"
