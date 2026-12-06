import re

def pedir_texto(mensagem):
    valor = input(mensagem)
    while valor == "":
        print("Este campo é obrigatório. Tente novamente.")
        valor = input(mensagem)
    return valor

def pedir_numero(mensagem):
    while True:
        valor = input(mensagem)
        if valor == "":
            print("Este campo é obrigatório. Tente novamente.")
            continue
        try:
            return float(valor)
        except ValueError:
            print("Introduza um número válido. Tente novamente.")

def pedir_email(mensagem):
    while True:
        valor = input(mensagem).strip()
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", valor):
            return valor
        print("Introduza um email válido. Tente novamente.")

def pedir_telefone(mensagem):
    while True:
        valor = input(mensagem)
        try:
            telefone = int(valor)
            if telefone > 0:
                return telefone
        except ValueError:
            pass
        print("Introduza um número de telefone inteiro e válido. Tente novamente.")

def pedir_id(mensagem):
    while True:
        valor = input(mensagem)
        try:
            idtele = int(valor)
            if idtele > 0:
                return idtele
        except ValueError:
            pass
        print("Introduza um ID válido. Tente novamente.")
