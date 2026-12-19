import importlib.util
import sqlite3
import unittest
from pathlib import Path


CAMINHO_LAB = (
    Path(__file__).resolve().parents[1]
    / "labs"
    / "sql-injection"
    / "app.py"
)
ESPEC = importlib.util.spec_from_file_location("sql_injection_lab", CAMINHO_LAB)
lab = importlib.util.module_from_spec(ESPEC)
ESPEC.loader.exec_module(lab)


class TestLaboratorioSQLInjection(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(":memory:")
        lab.inicializar_banco(self.conexao)

    def tearDown(self):
        self.conexao.close()

    def test_credenciais_de_demo_validas_funcionam_nas_duas_versoes(self):
        self.assertTrue(lab.login_vulneravel(self.conexao, "aluna", "senha-demo"))
        self.assertTrue(lab.login_seguro(self.conexao, "aluna", "senha-demo"))

    def test_entrada_de_injection_burla_somente_a_versao_vulneravel(self):
        usuario = "' OR '1'='1' -- "
        senha = "incorreta"

        self.assertTrue(lab.login_vulneravel(self.conexao, usuario, senha))
        self.assertFalse(lab.login_seguro(self.conexao, usuario, senha))

    def test_credenciais_incorretas_sao_rejeitadas_pela_versao_segura(self):
        self.assertFalse(lab.login_seguro(self.conexao, "aluna", "incorreta"))


if __name__ == "__main__":
    unittest.main()
