from database.db import get_connection

def listar_editais():
    with get_connection() as conn:
        cur = conn.execute("SELECT * FROM editais ORDER BY id DESC")
        return [dict(row) for row in cur.fetchall()]

def adicionar_edital(titulo, descricao=None, status="aberto"):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO editais (titulo, descricao, status) VALUES (?, ?, ?)",
            (titulo, descricao, status),
        )
        conn.commit()
