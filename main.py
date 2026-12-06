import os
import shutil
from database.tabela import criartabela
from operacoes.inserir import inserirtelemoveis
from operacoes.listar import listartelemoveis
from operacoes.apagar import apagartelemoveis
from operacoes.alterar import alterartelemoveis
from exportacao.exportar import exportar_para_csvpdf

def menu():
    criartabela()
    while True:
        print("\nBem-vindo à nossa humilde loja de reparações de telemoveis!")
        print("      =====Jorge&Telemoveis=====")
        print("\n--- Menu ---")
        print("1. Inserir Telemovel")
        print("2. Listar Telemovel")
        print("3. Apagar Telemovel")
        print("4. Alterar Telemovel")
        print("5. Exportar para CSV/PDF")
        print("6. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            inserirtelemoveis()
        elif opcao == '2':
            listartelemoveis()
        elif opcao == '3':
            apagartelemoveis()
        elif opcao == '4':
            alterartelemoveis()          
        elif opcao == '5':
            exportar_para_csvpdf()
        elif opcao == '6':
            print("Programa a encerrar. Até logo!")
            break
        else:
            print("Opção inválida.")


menu()