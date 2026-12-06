import sqlite3
from config import DB_PATH
from validacoes.validacoes import pedir_texto, pedir_numero, pedir_email, pedir_telefone

def inserirtelemoveis():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    nomecliente = pedir_texto("Nome do Cliente: ")
    email = pedir_email("Email: ")
    ntelefone = pedir_telefone("Número de Telefone: ")
    marca = pedir_texto("Marca: ")
    modelo = pedir_texto("Modelo: ")
    preco = pedir_numero("Preço: ")
    avaria = pedir_texto("Avaria: ")
    cursor.execute("INSERT INTO telemoveis (nomecliente, email, ntelefone, marca, modelo, preco, avaria) VALUES (?, ?, ?, ?, ?, ?, ?)", (nomecliente, email, ntelefone, marca, modelo, f"{preco:.2f}€", avaria))
    conn.commit()
    conn.close()
    print("Telemovel inserido.")
