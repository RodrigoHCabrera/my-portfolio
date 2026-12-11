import os

aviso = ""


def create_portfolio():
    pass


def open_portfolio():
    pass

#Menu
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
            create_portfolio()
        case "2":
            open_portfolio()
        case "3":
            break
        case _:
            aviso = "\nChoose a valid option, try again!"
