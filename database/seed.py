from database.db import get_connection

def seed():
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO concorrentes (nome, cnpj, contato, telefone) VALUES (?, ?, ?, ?)",
            ("Alpha Ltda", "12.345.678/0001-99", "João Silva", "(11) 99999-1111"),
        )
        conn.execute(
            "INSERT INTO editais (titulo, descricao, status) VALUES (?, ?, ?)",
            ("Edital 001/2025", "Aquisição de equipamentos eletrônicos", "aberto"),
        )
        conn.execute(
            "INSERT INTO anotacoes (edital_id, texto) VALUES (?, ?)",
            (1, "Analisar requisitos técnicos antes da submissão."),
        )
        conn.commit()
    print("🌱 Dados iniciais inseridos com sucesso!")

if __name__ == "__main__":
    seed()
