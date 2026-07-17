# Alura Album API - Copa do Mundo Tech

Esta é a API oficial do **Alura Album**, desenvolvida para carregar e servir dinamicamente as figurinhas do álbum digital. O servidor foi construído em Python utilizando a biblioteca **FastAPI**, oferecendo alta performance, validação de dados automática e documentação interativa.

---

## 🎯 Objetivo do Backend

O backend atua como provedor de dados e recursos de mídia para o frontend do álbum de figurinhas. Ele é responsável por:
1. **Listar as figurinhas disponíveis:** Retorna um catálogo com dados estruturados de cada personalidade (ID, Nome, Categoria, URL da imagem).
2. **Servir as imagens sob demanda:** Disponibiliza um endpoint dinâmico que busca os arquivos locais correspondentes aos IDs de forma inteligente.
3. **Liberar o acesso entre origens (CORS):** Permite que qualquer cliente web (frontend rodando em localhost, live server ou outros domínios) consuma a API livremente.

---

## 🚀 Funcionalidades Principais

* **Middleware CORS Integrado:** Configurado com `CORSMiddleware` para aceitar requisições de qualquer origem (`allow_origins=["*"]`), garantindo integração simplificada com o frontend.
* **Resolução Dinâmica com Glob:** O endpoint de imagens utiliza o padrão de busca `"{id:02d}[!0-9]*"` com a biblioteca `glob`. Isso permite que o backend encontre a imagem correta na pasta local (ex: `01-alan-turing.jpg` para o ID 1) mesmo que a extensão do arquivo mude (JPG, PNG, WebP, AVIF) ou que novos nomes sejam inseridos.
* **Tratamento de Exceções Nativo:** Retorna erro `404 Not Found` caso o cliente requisite uma figurinha cuja imagem correspondente ainda não exista no diretório `figurinhas/`.
* **Organização em Camadas de Categorias:** Organizado de acordo com o álbum do frontend em:
  * **IA** (Inteligência Artificial)
  * **PYTHON**
  * **BANCO DE DADOS**
  * **SISTEMAS OPERACIONAIS**
  * **BRASIL** (Celebridades Tech Brasil)

---

## 📁 Estrutura do Projeto

* 📄 **[main.py](main.py):** Código principal do servidor FastAPI contendo as definições de CORS, a lista estruturada das 30 figurinhas e os endpoints de API.
* 📂 **[figurinhas/](figurinhas):** Pasta contendo os arquivos de imagem locais das figurinhas.
  > [!NOTE]
  > O álbum suporta até 30 figurinhas. A figurinha de ID 30 ("Você") está comentada no código e inativa, pois sua imagem correspondente não está na pasta local. Caso queira ativá-la, basta adicionar uma imagem começando com `30` na pasta `figurinhas/` e descomentar a linha correspondente no [main.py](main.py).

---

## 🛠️ Como Executar o Projeto Localmente

### 1. Pré-requisitos
Certifique-se de ter o Python 3.10 ou superior instalado em seu sistema.

### 2. Ativar o Ambiente Virtual (.venv)
Navegue até a pasta deste projeto e ative o ambiente virtual para carregar as dependências:

* **No Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
* **No Windows (Prompt de Comando):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
* **No Linux / macOS:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Instalar Dependências (Se necessário)
As dependências essenciais do projeto são `fastapi` e `uvicorn`. Caso necessite reinstalá-las:
```bash
pip install fastapi uvicorn
```

### 4. Iniciar o Servidor Uvicorn
Para rodar a aplicação em modo de desenvolvimento (atualizando automaticamente ao salvar arquivos):
```bash
uvicorn main:app --reload
```

O console informará que a aplicação está executando localmente em: **`http://127.0.0.1:8000`**

---

## 🔌 Rotas da API (Endpoints)

### 1. Listar Figurinhas
* **Rota:** `GET /figurinhas`
* **Descrição:** Retorna a lista em formato JSON contendo todas as figurinhas ativas.
* **Exemplo de Retorno:**
  ```json
  [
    {
      "id": 1,
      "nome": "Alan Turing",
      "categoria": "IA",
      "imagem_url": "/figurinhas/1/imagem"
    }
  ]
  ```

### 2. Obter Imagem da Figurinha
* **Rota:** `GET /figurinhas/{id}/imagem`
* **Descrição:** Retorna o arquivo binário da imagem correspondente ao ID informado.
* **Parâmetro:** `{id}` (inteiro, ex: `1` a `30`).

### 3. Documentação Interativa da API
O FastAPI gera automaticamente duas interfaces de documentação interativa para teste de endpoints:
* **Swagger UI:** `http://127.0.0.1:8000/docs`
* **ReDoc:** `http://127.0.0.1:8000/redoc`
