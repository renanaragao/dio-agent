import sqlite3


def fazer_login(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    # Consultar o banco de dados para verificar as credenciais do usuário
    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario=? AND senha=?", (usuario, senha)
    )

    resultado = cursor.fetchone()
    conn.close()
    if resultado:
        return "Acesso concedido"
    else:
        return "Acesso negado"
