# API para Gerenciamento de Professores, Turmas e Alunos (AP1 DAM)

## Requisitos e Arquitetura Utilizada

[cite_start]Este projeto implementa uma API RESTful completa em **Flask**, seguindo o padrão **MVC (Model-Controller)**[cite: 2].

* [cite_start]**Estrutura:** Projeto em Flask estruturado em MVC (sem view)[cite: 2].
* [cite_start]**Funcionalidade:** Implementa **CRUD** completo (GET, POST, PUT, DELETE) para Professores, Turmas e Alunos[cite: 3].
* [cite_start]**Persistência:** Utiliza **SQLAlchemy ORM** com banco de dados **SQLite**[cite: 4].
* [cite_start]**Documentação:** A API está documentada via **Swagger/OpenAPI**[cite: 5].

## Como Rodar o Projeto

### 1. Ambiente Local (Python/venv)

1.  **Ative o Ambiente Virtual:** (Ex: `source venv/bin/activate`)
2.  **Instale as dependências:** `pip install -r requirements.txt`
3.  **Execute a aplicação:** `python app.py`

* **API URL:** `http://127.0.0.1:5000/`
* **Documentação Swagger:** `http://127.0.0.1:5000/swagger-ui`

### 2. Conteinerizado (Docker)

[cite_start]A aplicação está conteinerizada em **Docker**[cite: 8].

1.  **Construa a imagem Docker:**
    ```bash
    docker build -t api-dam-app .
    ```
2.  **Execute o container:**
    ```bash
    docker run -d -p 5000:5000 api-dam-app
    ```
A API estará acessível no mesmo endereço localmente.