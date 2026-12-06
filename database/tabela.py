import sqlite3
from config import DB_PATH

def criartabela():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS telemoveis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo_ticket TEXT GENERATED ALWAYS AS ('TCK-' || printf('%04d', id)) STORED,
            datacriacao DATETIME DEFAULT CURRENT_TIMESTAMP,
            nomecliente TEXT NOT NULL,
            email TEXT NOT NULL,
            ntelefone REAL NOT NULL,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            preco TEXT NOT NULL,
            avaria TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
