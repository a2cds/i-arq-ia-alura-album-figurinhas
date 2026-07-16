from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

# Cria a instância da aplicação FastAPI
app = FastAPI()

# Define o caminho absoluto da pasta de imagens para o servidor encontrar independente de onde for executado
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# Configura o serviço de arquivos estáticos na rota "/imgs" apontando para a pasta de imagens
app.mount("/imgs", StaticFiles(directory=PASTA_IMAGENS), name="imgs")

# Lista de figurinhas contendo os dados e a URL das imagens estáticas
figurinhas = [
    {"id": 1, "nome": "Alan Turing", "categoria": "IA", "imagem_url": "/imgs/01-alan-turing.jpg"},
    {"id": 2, "nome": "John McCarthy", "categoria": "IA", "imagem_url": "/imgs/02-john-mccarthy.jpg"}
]

# Endpoint para listar as figurinhas cadastradas
@app.get("/figurinhas")
def listar_figurinhas():
    return figurinhas

