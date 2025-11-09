from database.db import get_connection

def listar_anotacoes():
    with get_connection() as conn:
        cur = conn.execute(
            """SELECT a.id, a.texto, a.data_criacao, e.titulo AS edital
               FROM anotacoes a
               LEFT JOIN editais e ON a.edital_id = e.id
               ORDER BY a.data_criacao DESC"""
        )
        return [dict(row) for row in cur.fetchall()]

def adicionar_anotacao(edital_id, texto):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO anotacoes (edital_id, texto) VALUES (?, ?)",
            (edital_id, texto),
        )
        conn.commit()
