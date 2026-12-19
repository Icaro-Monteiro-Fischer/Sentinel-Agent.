"""Laboratório local de SQL injection; não realiza chamadas de rede."""

import sqlite3


USUARIO_DEMO = "aluna"
SENHA_DEMO = "senha-demo"


def inicializar_banco(conexao):
    """Cria a tabela e insere uma conta fictícia para os exercícios locais."""
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            usuario TEXT PRIMARY KEY,
            senha TEXT NOT NULL
        )
        """
    )
    # Até os dados de preparação são parametrizados; são credenciais fictícias.
    conexao.execute(
        "INSERT OR IGNORE INTO usuarios (usuario, senha) VALUES (?, ?)",
        (USUARIO_DEMO, SENHA_DEMO),
    )
    conexao.commit()


def login_vulneravel(conexao, usuario, senha):
    """Versão intencionalmente vulnerável, apenas para este laboratório isolado."""
    # INSEGURO: concatena entradas diretamente no texto SQL, permitindo que uma
    # entrada altere a estrutura da consulta. Não use esse padrão em aplicações.
    consulta = (
        "SELECT 1 FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "' LIMIT 1"
    )
    return conexao.execute(consulta).fetchone() is not None


def login_seguro(conexao, usuario, senha):
    """Versão corrigida: o banco recebe a consulta e os valores separadamente."""
    # SEGURO: placeholders fazem com que as entradas sejam tratadas como dados,
    # e não como parte da sintaxe SQL.
    consulta = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ? LIMIT 1"
    return conexao.execute(consulta, (usuario, senha)).fetchone() is not None


def main():
    """Executa uma tentativa de login contra um banco SQLite em memória."""
    print("Laboratório educacional local de SQL injection (SQLite em memória).")
    print("Conta fictícia para teste: aluna / senha-demo")
    versao = input("Escolha a versão [vulneravel/segura]: ").strip().lower()
    if versao not in {"vulneravel", "segura"}:
        print("Opção inválida. Escolha 'vulneravel' ou 'segura'.")
        return

    usuario = input("Usuário: ")
    senha = input("Senha: ")
    conexao = sqlite3.connect(":memory:")
    try:
        inicializar_banco(conexao)
        autenticado = (
            login_vulneravel(conexao, usuario, senha)
            if versao == "vulneravel"
            else login_seguro(conexao, usuario, senha)
        )
        print("Acesso concedido" if autenticado else "Acesso negado")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
