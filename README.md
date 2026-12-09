# API DAM: Professores, Turmas e Alunos

API REST em **Flask** para gerenciar professores, turmas e alunos, organizada no padrão **MVC** (models, controllers e schemas, sem camada de view).

## O que ela faz
- CRUD completo (GET, POST, PUT, DELETE) para **professores**, **turmas** e **alunos**
- Validação de dados com **marshmallow** e checagem de chaves estrangeiras (ex.: não cria aluno em turma inexistente)
- Tratamento de erros de integridade com respostas claras (400 e 404)
- Documentação automática com **Swagger/OpenAPI** (Flask-Smorest)

## Stack
Python 3.11 · Flask · Flask-SQLAlchemy · SQLite · Flask-Smorest · marshmallow · Gunicorn · Docker

## Estrutura
```
api-dam-mvc/
├── app.py            # cria a aplicação e registra os blueprints
├── config.py         # configurações
├── schemas.py        # validação e serialização (marshmallow)
├── models/           # Professor, Turma, Aluno (SQLAlchemy)
└── controllers/      # rotas de cada recurso
```

## Como rodar

**Com Python**
```bash
cd api-dam-mvc
python -m venv venv
venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

**Com Docker**
```bash
cd api-dam-mvc
docker build -t api-dam-app .
docker run -p 5000:5000 api-dam-app
```

- API: `http://127.0.0.1:5000/`
- Swagger: `http://127.0.0.1:5000/swagger-ui`

## O que aprendi
Organizar uma API em camadas, validar entrada antes de tocar no banco, documentar endpoints automaticamente e empacotar a aplicação em container com servidor de produção (Gunicorn).

---
Projeto da disciplina de Desenvolvimento de APIs e Microsserviços, curso de ADS da Impacta.
