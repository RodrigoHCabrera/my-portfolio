from decimal import Decimal, InvalidOperation
import os


def alert(aviso):
    os.system("clear")

    if aviso:
        print(aviso)
        aviso = ""

    return aviso


def ask_number():
    os.system("clear")

    amount = input("Enter the quantity: ")

    try:
        amount = Decimal(amount)

        return amount
    except InvalidOperation as exc:
        raise ValueError("Enter a valid number (use . for decimals!)\n") from exc
