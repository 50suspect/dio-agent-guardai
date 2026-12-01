import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    # Os parâmetros são enviados separadamente; não são interpretados como SQL.
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        with conexao:
            with closing(conexao.execute(
                "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?",
                (usuario, senha),
            )) as cursor:
                resultado = cursor.fetchone()

    if resultado:
        return "Acesso Permitido."
    return "Acesso Negado."
