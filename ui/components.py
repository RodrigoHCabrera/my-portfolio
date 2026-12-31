from decimal import Decimal, InvalidOperation
import os


def alert(aviso):
    os.system("clear")

    if aviso:
        print(aviso)
        aviso = ""

    return aviso


def ask_number(question):
    os.system("clear")

    value = input(question)

    try:
        value = Decimal(value)

        return value
    except InvalidOperation as exc:
        raise ValueError("Enter a valid number (use . for decimals!)\n") from exc
