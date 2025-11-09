from flask import Flask, jsonify, request
from models.concorrente import listar_concorrentes, adicionar_concorrente

app = Flask(__name__)

# -------------------------------
# Rotas simples de teste
# -------------------------------
@app.route("/")
def home():
    return jsonify({"mensagem": "API do Agente Hunter está online!"})


# -------------------------------
# Rotas de concorrentes
# -------------------------------
@app.route("/api/concorrentes", methods=["GET"])
def get_concorrentes():
    """Retorna todos os concorrentes."""
    return jsonify(listar_concorrentes())


@app.route("/api/concorrentes", methods=["POST"])
def post_concorrente():
    """Adiciona um novo concorrente."""
    data = request.json
    if not data or "nome" not in data:
        return jsonify({"erro": "Campo 'nome' é obrigatório"}), 400

    adicionar_concorrente(
        data["nome"],
        data.get("cnpj"),
        data.get("contato"),
        data.get("telefone"),
    )
    return jsonify({"mensagem": "Concorrente adicionado com sucesso!"}), 201


# -------------------------------
# Inicialização do app
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
