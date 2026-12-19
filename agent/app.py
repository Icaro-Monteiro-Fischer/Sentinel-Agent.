import sqlite3

from argon2 import PasswordHasher
from argon2.exceptions import VerificationError


# Caminho do arquivo SQLite que armazena os dados dos usuários.
DB_PATH = "usuarios.db"
# Objeto usado tanto para criar quanto para verificar hashes de senha com Argon2.
_hasher = PasswordHasher()


def _conectar():
    # Abre a conexão; o SQLite cria o arquivo se ele ainda não existir.
    conexao = sqlite3.connect(DB_PATH)
    try:
        # Cria a tabela na primeira execução. A senha nunca é armazenada em texto puro.
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS usuarios (
                usuario TEXT PRIMARY KEY,
                senha_hash TEXT NOT NULL
            )
            """
        )
        # Lê os nomes das colunas para conferir se o banco tem o formato esperado.
        colunas = {
            linha[1]
            for linha in conexao.execute("PRAGMA table_info(usuarios)").fetchall()
        }
        # Interrompe a operação se houver um banco antigo incompatível.
        if not {"usuario", "senha_hash"}.issubset(colunas):
            raise RuntimeError(
                "A tabela usuarios existente precisa ser migrada para usar senha_hash."
            )
        # Confirma as alterações de criação da tabela e devolve a conexão aberta.
        conexao.commit()
        return conexao
    except Exception:
        # Fecha a conexão se ocorrer um erro durante a preparação do banco.
        conexao.close()
        raise


def cadastrar_usuario(usuario, senha):
    # Converte a senha em um hash seguro antes de salvá-la no banco.
    senha_hash = _hasher.hash(senha)
    conexao = _conectar()
    try:
        # Usa parâmetros separados do SQL para evitar SQL injection.
        conexao.execute(
            "INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)",
            (usuario, senha_hash),
        )
        # Persiste o novo usuário no banco.
        conexao.commit()
    finally:
        # Garante que a conexão seja fechada mesmo se o cadastro falhar.
        conexao.close()


def fazer_login(usuario, senha):
    conexao = _conectar()
    try:
        # Busca o hash do usuário usando uma consulta parametrizada.
        resultado = conexao.execute(
            "SELECT senha_hash FROM usuarios WHERE usuario = ?",
            (usuario,),
        ).fetchone()
    finally:
        # A consulta terminou; fecha a conexão mesmo em caso de erro.
        conexao.close()

    # Se o usuário não existe, não há hash para comparar.
    if resultado is None:
        return "Acesso negado"

    try:
        # Compara a senha informada com o hash armazenado, sem recuperar a senha original.
        _hasher.verify(resultado[0], senha)
    except VerificationError:
        # O hash não corresponde à senha informada.
        return "Acesso negado"

    # A verificação foi concluída sem erro: as credenciais são válidas.
    return "Acesso concedido"
