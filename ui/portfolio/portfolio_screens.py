from decimal import Decimal, InvalidOperation
import os

from domain.portfolio import Portfolio
from ui.context import AppContext
from ui.market.market_screens import menu_market


def create_portfolio(context: AppContext):

    os.system("clear")

    portfolio_name = input("Write a name for your portfolio: ")

    try:
        context.repository.create_portfolio(portfolio_name=portfolio_name)
        return "Portfolio created successfully!"

    except ValueError as e:
        return str(e)


def menu_portfolio(portfolio: Portfolio, context: AppContext):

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
                    aviso = "Enter a valid number (use . for decimals!)\n"
            case "2":
                os.system("clear")

                cash_withdrawn = input("Enter the quantity: ")

                try:
                    cash_withdrawn = Decimal(cash_withdrawn)
                    portfolio.withdraw(cash_withdrawn)

                except ValueError as e:
                    aviso = str(e)
                except InvalidOperation:
                    aviso = "Enter a valid number (use . for decimals!)\n"

            case "3":
                menu_market(context)

            case "4":
                break
            case _:
                aviso = "Choose a valid option, try again!\n"


def open_portfolio(context: AppContext):

    aviso = ""

    while True:
        os.system("clear")

        if aviso:
            print(aviso)
            aviso = ""

        portfolio_name_list = context.repository.list_portfolios()
        if not portfolio_name_list:
            return "No portfolios yet. Create one first!"
        for number, portfolio_name in enumerate(portfolio_name_list, start=1):
            print(f"{number}. {portfolio_name}")

        print("\n(press Enter to go back)")

        portfolio_name = input("\nChoose a portfolio: ")

        if not portfolio_name:
            break

        try:
            portfolio = context.repository.open_portfolio(portfolio_name=portfolio_name)
            menu_portfolio(portfolio, context)
        except ValueError as e:
            aviso = str(e)
