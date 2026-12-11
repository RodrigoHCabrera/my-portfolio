import os
from Portfolio import Portfolio

aviso = ""
portfolios = {}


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


def open_portfolio():

    os.system("clear")

    if not portfolios:
        return "The list of porfolios is empty, create a new one!"
    else:
        for number, portfolio_name in enumerate(portfolios, start=1):
            print(f"{number}. {portfolio_name}")

    portfolio_name = input("\nChoose a portfolio: ")
    portfolio_name = portfolio_name.strip()

    if portfolio_name not in portfolios:
        return "Choose a valid option!"
    else:
        portfolio = portfolios[portfolio_name]
        print(f"{portfolio.name}")
        print(f"{portfolio.cash}")
        input("press enter to continue...")


# Menu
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
