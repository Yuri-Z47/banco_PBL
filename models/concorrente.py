from database.db import get_connection

def listar_concorrentes():
    with get_connection() as conn:
        cur = conn.execute("SELECT * FROM concorrentes ORDER BY nome")
        return [dict(row) for row in cur.fetchall()]

def adicionar_concorrente(nome, cnpj=None, contato=None, telefone=None):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO concorrentes (nome, cnpj, contato, telefone) VALUES (?, ?, ?, ?)",
            (nome, cnpj, contato, telefone),
        )
        conn.commit()
