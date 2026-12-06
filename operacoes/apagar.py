import sqlite3
from config import DB_PATH
from validacoes.validacoes import pedir_id

def apagartelemoveis():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    idtele = pedir_id("ID do telemovel a apagar: ")
    cursor.execute("DELETE FROM telemoveis WHERE id = ?", (idtele,))
    conn.commit()
    afetadas = cursor.rowcount
    conn.close()

    if afetadas > 0:
        print("Telemovel apagado.")
    else:
        print("ID não encontrado.")
