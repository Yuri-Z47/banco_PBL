from database.db import get_connection

def test_conexao():
    try:
        with get_connection() as conn:
            conn.execute("SELECT 1")
        print("✅ Conexão com o banco bem-sucedida!")
    except Exception as e:
        print("❌ Falha ao conectar:", e)

if __name__ == "__main__":
    test_conexao()
