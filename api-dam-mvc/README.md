# API para Gerenciamento de Professores, Turmas e Alunos (AP1 DAM)

## Requisitos e Arquitetura Utilizada

Este projeto implementa uma API RESTful completa em **Flask**, seguindo o padrão **MVC (Model-Controller)**.

* **Estrutura:** Projeto em Flask estruturado em MVC (sem view).
* **Funcionalidade:** Implementa **CRUD** completo (GET, POST, PUT, DELETE) para Professores, Turmas e Alunos.
* **Persistência:** Utiliza **SQLAlchemy ORM** com banco de dados **SQLite**.
* **Documentação:** A API está documentada via **Swagger/OpenAPI**.

## Como Rodar o Projeto

### 1. Ambiente Local (Python/venv)

1.  **Ative o Ambiente Virtual:** (Ex: `source venv/bin/activate`)
2.  **Instale as dependências:** `pip install -r requirements.txt`
3.  **Execute a aplicação:** `python app.py`

* **API URL:** `http://127.0.0.1:5000/`
* **Documentação Swagger:** `http://127.0.0.1:5000/swagger-ui`

### 2. Conteinerizado (Docker)

A aplicação está conteinerizada em **Docker**.

1.  **Construa a imagem Docker:**
    ```bash
    docker build -t api-dam-app .
    ```
2.  **Execute o container:**
    ```bash
    docker run -d -p 5000:5000 api-dam-app
    ```
A API estará acessível no mesmo endereço localmente.