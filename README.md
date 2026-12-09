# 🏫 API DAM: Professores, Turmas e Alunos

[![CI](https://github.com/rafaelferracinidev/api-dam-mvc/actions/workflows/ci.yml/badge.svg)](https://github.com/rafaelferracinidev/api-dam-mvc/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST-000000?logo=flask)
![OpenAPI](https://img.shields.io/badge/OpenAPI-Swagger-85EA2D?logo=swagger&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)

API REST em **Flask** para gestão escolar, organizada no padrão **MVC** (models, controllers e schemas), com documentação **Swagger/OpenAPI** gerada automaticamente.

## ✨ Funcionalidades
- CRUD completo de **professores**, **turmas** e **alunos**
- Relacionamentos 1:N (professor → turmas → alunos) com **validação de chave estrangeira** (não cria turma para professor inexistente)
- Validação de entrada com **marshmallow** (erros 422 com detalhe do campo)
- Swagger UI interativo em `/swagger-ui`
- Testes automatizados com **pytest** rodando no **GitHub Actions**
- Imagem **Docker** servida com **Gunicorn**

## 🧱 Stack
Python 3.12 · Flask · flask-smorest (OpenAPI) · Flask-SQLAlchemy · SQLite · marshmallow · pytest · Docker · Gunicorn · GitHub Actions

## 🗂️ Estrutura
```
api-dam-mvc/
├── app.py            # application factory (create_app)
├── config.py         # configurações via variáveis de ambiente
├── extensions.py     # instância do SQLAlchemy
├── schemas.py        # validação e serialização (marshmallow)
├── models/           # Professor, Turma, Aluno
├── controllers/      # rotas de cada recurso
└── tests/            # testes da API
```

## 🚀 Como rodar

**Com Docker**
```bash
git clone https://github.com/rafaelferracinidev/api-dam-mvc.git
cd api-dam-mvc/api-dam-mvc
docker build -t api-dam .
docker run -p 5000:5000 api-dam
```

**Com Python**
```bash
cd api-dam-mvc
python -m venv .venv
.venv\Scripts\activate        # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Acesse a documentação em **http://localhost:5000/swagger-ui**.

**Testes**
```bash
pip install -r requirements-dev.txt
pytest -v
```

## 📡 Endpoints
| Recurso | Rotas |
|---|---|
| Professores | `GET/POST /professores/` · `GET/PUT/DELETE /professores/<id>` |
| Turmas | `GET/POST /turmas/` · `GET/PUT/DELETE /turmas/<id>` |
| Alunos | `GET/POST /alunos/` · `GET/PUT/DELETE /alunos/<id>` |

## 🧠 O que pratiquei
Organização em camadas (MVC), application factory, validação antes de tocar no banco, documentação automática de API, testes de integração com banco em memória e containerização com servidor de produção.

---
Projeto da disciplina de Desenvolvimento de APIs e Microsserviços (ADS, Impacta) · **Rafael Ferracini** · [LinkedIn](https://www.linkedin.com/in/rafael-ferracini-b7b571143)
