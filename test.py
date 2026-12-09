import importlib
import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database.tabela as tabela_mod
import exportacao.exportar as exportar_mod
from validacoes.validacoes import (
    pedir_email,
    pedir_id,
    pedir_numero,
    pedir_telefone,
    pedir_texto,
)


class TestValidacoes(unittest.TestCase):
    """Testa todas as funções de validação e tratamento de dados inválidos."""

    @patch("builtins.input", side_effect=["", "Samsung"])
    @patch("builtins.print")
    def test_pedir_texto_vazio_e_valido(self, mock_print, mock_input):
        resultado = pedir_texto("Marca: ")
        self.assertEqual(resultado, "Samsung")
        mock_print.assert_called_once_with(
            "Este campo é obrigatório. Tente novamente."
        )

    @patch("builtins.input", side_effect=["", "abc", "150.50"])
    @patch("builtins.print")
    def test_pedir_numero_invalido_e_valido(self, mock_print, mock_input):
        resultado = pedir_numero("Preço: ")
        self.assertEqual(resultado, 150.50)
        mock_print.assert_any_call("Este campo é obrigatório. Tente novamente.")
        mock_print.assert_any_call("Introduza um número válido. Tente novamente.")

    @patch("builtins.input", side_effect=["email-sem-arroba", "user@dominio", "cliente@loja.pt"])
    @patch("builtins.print")
    def test_pedir_email_invalido_e_valido(self, mock_print, mock_input):
        resultado = pedir_email("Email: ")
        self.assertEqual(resultado, "cliente@loja.pt")
        self.assertEqual(mock_print.call_count, 2)
        mock_print.assert_called_with("Introduza um email válido. Tente novamente.")

    @patch("builtins.input", side_effect=["nove", "-912345678", "0", "912345678"])
    @patch("builtins.print")
    def test_pedir_telefone_invalido_e_valido(self, mock_print, mock_input):
        resultado = pedir_telefone("Telefone: ")
        self.assertEqual(resultado, 912345678)
        self.assertEqual(mock_print.call_count, 3)
        mock_print.assert_called_with(
            "Introduza um número de telefone inteiro e válido. Tente novamente."
        )

    @patch("builtins.input", side_effect=["xyz", "0", "-3", "2"])
    @patch("builtins.print")
    def test_pedir_id_invalido_e_valido(self, mock_print, mock_input):
        resultado = pedir_id("ID: ")
        self.assertEqual(resultado, 2)
        self.assertEqual(mock_print.call_count, 3)
        mock_print.assert_called_with("Introduza um ID válido. Tente novamente.")


class TestBaseDados(unittest.TestCase):
    """Testa a criação da tabela real, geração automática de tickets e operações CRUD."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_db = Path(self.temp_dir.name) / "teste_telemoveis.db"
        self.patcher = patch.object(tabela_mod, "DB_PATH", self.temp_db)
        self.patcher.start()
        tabela_mod.criartabela()
        self.conn = sqlite3.connect(self.temp_db)
        self.cursor = self.conn.cursor()

    def tearDown(self):
        self.conn.close()
        self.patcher.stop()
        self.temp_dir.cleanup()

    def test_inserir_e_gerar_ticket_automatico(self):
        self.cursor.execute(
            """
            INSERT INTO telemoveis (nomecliente, email, ntelefone, marca, modelo, preco, avaria)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            ("João Silva", "joao@email.pt", 912345678, "Apple", "iPhone 13", "150.00", "Ecrã partido"),
        )
        self.conn.commit()

        self.cursor.execute("SELECT id, codigo_ticket, datacriacao, nomecliente, marca FROM telemoveis")
        registo = self.cursor.fetchone()

        self.assertIsNotNone(registo)
        self.assertEqual(registo[0], 1)
        self.assertEqual(registo[1], "TCK-0001")
        self.assertIsNotNone(registo[2])
        self.assertEqual(registo[3], "João Silva")
        self.assertEqual(registo[4], "Apple")

    def test_alterar_registo_existente(self):
        self.cursor.execute(
            """
            INSERT INTO telemoveis (nomecliente, email, ntelefone, marca, modelo, preco, avaria)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            ("Maria Santos", "maria@email.pt", 934567890, "Samsung", "Galaxy S23", "90.00", "Bateria"),
        )
        self.conn.commit()

        self.cursor.execute(
            "UPDATE telemoveis SET preco = ?, avaria = ? WHERE id = ?",
            ("110.00", "Bateria e conector de carga", 1),
        )
        self.conn.commit()

        self.cursor.execute("SELECT preco, avaria FROM telemoveis WHERE id = 1")
        atualizado = self.cursor.fetchone()
        self.assertEqual(atualizado, ("110.00", "Bateria e conector de carga"))

    def test_apagar_registo_existente(self):
        self.cursor.execute(
            """
            INSERT INTO telemoveis (nomecliente, email, ntelefone, marca, modelo, preco, avaria)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            ("Carlos Dias", "carlos@email.pt", 961112233, "Xiaomi", "Redmi Note 12", "65.00", "Altifalante"),
        )
        self.conn.commit()

        self.cursor.execute("DELETE FROM telemoveis WHERE id = 1")
        self.conn.commit()

        self.cursor.execute("SELECT * FROM telemoveis WHERE id = 1")
        self.assertIsNone(self.cursor.fetchone())

    def test_restricao_not_null_impede_campos_nulos(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.cursor.execute(
                """
                INSERT INTO telemoveis (nomecliente, email, ntelefone, marca, modelo, preco, avaria)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (None, "erro@email.pt", 910000000, "Sony", "Xperia", "80.00", "Sem som"),
            )


class TestExportacaoEMenu(unittest.TestCase):
    """Testa a geração de relatórios CSV/PDF e o comportamento do menu principal."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.orig_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)

        self.temp_db = Path(self.temp_dir.name) / "export_teste.db"
        self.patcher_tabela = patch.object(tabela_mod, "DB_PATH", self.temp_db)
        self.patcher_exportar = patch.object(exportar_mod, "DB_PATH", self.temp_db)
        self.patcher_tabela.start()
        self.patcher_exportar.start()
        tabela_mod.criartabela()

    def tearDown(self):
        os.chdir(self.orig_cwd)
        self.patcher_exportar.stop()
        self.patcher_tabela.stop()
        self.temp_dir.cleanup()

    @patch("builtins.print")
    def test_exportar_csv_e_pdf_com_descricao_longa(self, mock_print):
        conn = sqlite3.connect(self.temp_db)
        conn.execute(
            """
            INSERT INTO telemoveis (nomecliente, email, ntelefone, marca, modelo, preco, avaria)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "Ana Ferreira",
                "ana.ferreira@email.pt",
                919876543,
                "Huawei",
                "P30 Pro",
                "140.00",
                "Equipamento caiu dentro de água, apresenta manchas no ecrã OLED e não reconhece o carregador rápido.",
            ),
        )
        conn.commit()
        conn.close()

        exportar_mod.exportar_para_csvpdf()

        csv_path = Path(self.temp_dir.name) / "telemoveis.csv"
        pdf_path = Path(self.temp_dir.name) / "telemoveis.pdf"

        self.assertTrue(csv_path.exists())
        self.assertTrue(pdf_path.exists())
        self.assertGreater(csv_path.stat().st_size, 0)
        self.assertGreater(pdf_path.stat().st_size, 0)
        mock_print.assert_called_with(
            "Dados exportados para telemoveis.csv e telemoveis.pdf."
        )

    @patch("database.tabela.criartabela")
    @patch("builtins.input", side_effect=["99", "abc", "6"])
    @patch("builtins.print")
    def test_menu_opcao_invalida_e_encerrar(self, mock_print, mock_input, mock_criar):
        if "main" in sys.modules:
            importlib.reload(sys.modules["main"])
        else:
            import main  # noqa: F401

        mock_print.assert_any_call("Opção inválida.")
        mock_print.assert_any_call("Programa a encerrar. Até logo!")


if __name__ == "__main__":
    unittest.main(verbosity=2)