import os
from Portfolio import Portfolio

aviso = ""
portfolios = {}


def create_portfolio():

    os.system("clear")

    portfolio_name = input("Write a name for your portfolio: ")
    portfolio_name = portfolio_name.strip()

    if not portfolio_name:
        return "Choose a valid name"

    elif portfolio_name not in portfolios:
        portfolios[portfolio_name] = Portfolio(name=portfolio_name)
        return "Portfolio created successfully"

    else:
        return "This portfolio already exists"


def open_portfolio():
    pass


# Menu
while True:
    os.system("clear")

    if aviso != "":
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
            open_portfolio()
        case "3":
            break
        case _:
            aviso = "\nChoose a valid option, try again!"
