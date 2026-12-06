import sqlite3
from config import DB_PATH

def listartelemoveis():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, codigo_ticket, nomecliente, email, ntelefone, marca, modelo, preco, avaria FROM telemoveis")
    registos = cursor.fetchall()
    conn.close()

    print("\n--- Telemoveis ---")
    if not registos:
        print("Sem registos.")
    else:
        for idtele, codigotck, nomecliente, email, ntelefone, marca, modelo, preco, avaria in registos:
            print(f" codigo_ticket: {codigotck} | ID: {idtele} | Nome: {nomecliente} | Email: {email} | Telefone: {ntelefone} | Marca: {marca} | Modelo: {modelo} | Preço: {preco} | Avaria: {avaria}")
