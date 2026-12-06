import sqlite3
from config import DB_PATH
from validacoes.validacoes import pedir_texto, pedir_numero, pedir_email, pedir_telefone, pedir_id

# Altera os dados de um telemóvel já registado na base de dados.
def alterartelemoveis():
    # Abre a ligação à base de dados e cria um cursor para executar consultas SQL.
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Pede ao utilizador o ID do telemóvel que pretende alterar.
    idtele = pedir_id("ID do telemovel a alterar: ")

    # Procura na tabela "telemoveis" o registo correspondente ao ID indicado.
    cursor.execute("SELECT * FROM telemoveis WHERE id = ?", (idtele,))
    registo = cursor.fetchone()

    # Verifica se o telemóvel foi encontrado.
    if registo:
        # Pede os novos valores, mostrando ao utilizador os valores atuais de cada campo.
        nomecliente = pedir_texto(f"Nome do Cliente (atual: {registo[3]}): ")
        email = pedir_email(f"Email (atual: {registo[4]}): ")
        ntelefone = pedir_telefone(f"Número de Telefone (atual: {registo[5]}): ")
        marca = pedir_texto(f"Marca (atual: {registo[6]}): ")
        modelo = pedir_texto(f"Modelo (atual: {registo[7]}): ")
        preco = pedir_numero(f"Preço (atual: {registo[8]}): ")
        avaria = pedir_texto(f"Avaria (atual: {registo[9]}): ")
        # Atualiza todos os dados do registo correspondente ao ID fornecido.
        cursor.execute("UPDATE telemoveis SET nomecliente = ?, email = ?, ntelefone = ?, marca = ?, modelo = ?, preco = ?, avaria = ? WHERE id = ?", (nomecliente, email, ntelefone, marca, modelo, f"{preco:.2f}€", avaria, idtele))

        # Guarda definitivamente a alteração na base de dados.
        conn.commit()
        print("Telemovel alterado.")
    else:
        # Informa o utilizador caso não exista um telemóvel com esse ID.
        print("ID não encontrado.")

    # Fecha a ligação à base de dados para libertar recursos.
    conn.close()
