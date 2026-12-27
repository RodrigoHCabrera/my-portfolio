import os
from domain.market import Market
from domain.portfolio import Portfolio
from decimal import Decimal, InvalidOperation

aviso = ""
portfolios = {}
market = Market()


def create_portfolio():

    os.system("clear")

    portfolio_name = input("Write a name for your portfolio: ")
    portfolio_name = portfolio_name.strip()

    if not portfolio_name:
        return "Choose a valid name!"

    elif portfolio_name not in portfolios:
        portfolios[portfolio_name] = Portfolio(name=portfolio_name)
        return "Portfolio created successfully!"

    else:
        return "This portfolio already exists"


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

        if not portfolios:
            return "The list of porfolios is empty, create a new one!"
        else:
            for number, portfolio_name in enumerate(portfolios, start=1):
                print(f"{number}. {portfolio_name}")

        print("\n(press Enter to go back)")

        portfolio_name = input("\nChoose a portfolio: ")

        portfolio_name = portfolio_name.strip()

        if not portfolio_name:
            break
        elif portfolio_name not in portfolios:
            aviso = "Choose a valid option, try again!\n"
        else:
            portfolio = portfolios[portfolio_name]
            menu_portfolio(portfolio)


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
