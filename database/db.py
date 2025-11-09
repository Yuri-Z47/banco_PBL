import sqlite3
from pathlib import Path

# Caminho absoluto do arquivo do banco (dentro da pasta database)
DB_PATH = Path(__file__).resolve().parent / "produtos.db"

def get_connection():
    """Abre conexão com o banco de dados SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # permite acessar colunas por nome
    conn.execute("PRAGMA foreign_keys = ON")  # ativa chaves estrangeiras
    return conn

def init_db():
    """Cria as tabelas no banco usando o script schema.sql."""
    schema_path = Path(__file__).resolve().parent / "schema.sql"
    if not schema_path.exists():
        print("⚠️ Arquivo schema.sql não encontrado!")
        return

    with get_connection() as conn, open(schema_path, "r", encoding="utf-8") as f:
        sql_script = f.read()
        conn.executescript(sql_script)
        print("✅ Banco de dados criado com sucesso!")

if __name__ == "__main__":
    init_db()