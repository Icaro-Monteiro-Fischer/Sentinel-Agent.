import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

import agent.app as app


class TestAutenticacao(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self.temp_dir.name) / "usuarios.db")
        self.db_path_patch = patch.object(app, "DB_PATH", self.db_path, create=True)
        self.db_path_patch.start()

    def tearDown(self):
        self.db_path_patch.stop()
        self.temp_dir.cleanup()

    def test_cadastro_guarda_hash_e_login_valido_autentica(self):
        app.cadastrar_usuario("aluna", "senha-forte")

        with closing(sqlite3.connect(self.db_path)) as conexao:
            senha_hash = conexao.execute(
                "SELECT senha_hash FROM usuarios WHERE usuario = ?", ("aluna",)
            ).fetchone()[0]

        self.assertNotEqual(senha_hash, "senha-forte")
        self.assertTrue(senha_hash.startswith("$argon2id$"))
        self.assertEqual(app.fazer_login("aluna", "senha-forte"), "Acesso concedido")

    def test_senha_incorreta_e_usuario_inexistente_sao_negados(self):
        app.cadastrar_usuario("aluna", "senha-forte")

        self.assertEqual(app.fazer_login("aluna", "outra-senha"), "Acesso negado")
        self.assertEqual(app.fazer_login("nao-existe", "senha-forte"), "Acesso negado")


if __name__ == "__main__":
    unittest.main()
