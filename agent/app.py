import sqlite3

def fazer_login(usuario, senha):
    try:
        conexao = sqlite3.connect("banco_de_dados.db")
        try:
            cursor = conexao.execute(
                "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            )
            resultado = cursor.fetchone()
        finally:
            conexao.close()
    except sqlite3.Error:
        return "Acesso Negado."

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."