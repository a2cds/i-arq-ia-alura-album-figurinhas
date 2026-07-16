from fastapi import FastAPI

# Cria a instância da aplicação FastAPI
app = FastAPI()

# Define o endpoint para a rota raiz ("/") usando o método HTTP GET
@app.get("/")
def hello_world():
    # Retorna uma mensagem em formato JSON (representada por um dicionário Python)
    return {"mensagem": "Olá, mundo! 🌍"}

# Define o endpoint para listar as figurinhas usando o método HTTP GET
@app.get("/figurinhas")
def listar_figurinhas():
    # Retorna uma lista de dicionários representando as figurinhas de exemplo
    return [
        {"id": 1, "nome": "Alan Turing", "categoria": "IA"},
        {"id": 2, "nome": "John McCarthy", "categoria": "IA"}
    ]
