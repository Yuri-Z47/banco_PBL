-- Tabela de concorrentes
CREATE TABLE IF NOT EXISTS concorrentes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cnpj TEXT,
    contato TEXT,
    telefone TEXT
);

-- Tabela de editais
CREATE TABLE IF NOT EXISTS editais (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descricao TEXT,
    status TEXT CHECK(status IN ('aberto','fechado')) DEFAULT 'aberto'
);

-- Tabela de anotações
CREATE TABLE IF NOT EXISTS anotacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    edital_id INTEGER,
    texto TEXT,
    data_criacao TEXT DEFAULT (datetime('now')),
    FOREIGN KEY (edital_id) REFERENCES editais(id) ON DELETE CASCADE
);
