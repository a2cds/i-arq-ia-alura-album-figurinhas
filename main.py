from fastapi import FastAPI

# Cria a instância da aplicação FastAPI
app = FastAPI()

# Define o endpoint para a rota raiz ("/") usando o método HTTP GET
@app.get("/")
def hello_world():
    # Retorna uma mensagem em formato JSON (representada por um dicionário Python)
    return {"mensagem": "Olá, mundo! 🌍"}
