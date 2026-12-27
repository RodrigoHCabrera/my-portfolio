import os
from domain.market import Market

from domain.portfolio_repository import PortfolioRepository
from ui.context import AppContext
from ui.portfolio.portfolio_screens import create_portfolio, open_portfolio


def main_menu():

    aviso = ""
    repository = PortfolioRepository()
    market = Market()
    context = AppContext(market, repository)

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
                aviso = create_portfolio(context)
            case "2":
                aviso = open_portfolio(context)
            case "3":
                break
            case _:
                aviso = "\nChoose a valid option, try again!"
