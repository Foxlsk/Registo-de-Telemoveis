import sqlite3
from config import DB_PATH
from validacoes.validacoes import pedir_texto, pedir_numero, pedir_email, pedir_telefone, pedir_id


def alterartelemoveis():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    idtele = pedir_id("ID do telemovel a alterar: ")
    cursor.execute("SELECT * FROM telemoveis WHERE id = ?", (idtele,))
    registo = cursor.fetchone()

    if registo:
        nomecliente = pedir_texto(f"Nome do Cliente (atual: {registo[3]}): ")
        email = pedir_email(f"Email (atual: {registo[4]}): ")
        ntelefone = pedir_telefone(f"Número de Telefone (atual: {registo[5]}): ")
        marca = pedir_texto(f"Marca (atual: {registo[6]}): ")
        modelo = pedir_texto(f"Modelo (atual: {registo[7]}): ")
        preco = pedir_numero(f"Preço (atual: {registo[8]}): ")
        avaria = pedir_texto(f"Avaria (atual: {registo[9]}): ")
        cursor.execute("UPDATE telemoveis SET nomecliente = ?, email = ?, ntelefone = ?, marca = ?, modelo = ?, preco = ?, avaria = ? WHERE id = ?", (nomecliente, email, ntelefone, marca, modelo, f"{preco:.2f}€", avaria, idtele))
        
        conn.commit()
        print("Telemovel alterado.")
    else:
        print("ID não encontrado.")
    conn.close()
