import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app  # noqa: E402


@pytest.fixture
def client():
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"})
    return app.test_client()


def criar_professor(client, nome="Ana Souza"):
    resp = client.post("/professores/", json={"nome": nome, "idade": 40, "materia": "Matemática"})
    assert resp.status_code == 201
    return resp.get_json()["id"]


def criar_turma(client, professor_id):
    resp = client.post("/turmas/", json={"descricao": "1º A", "professor_id": professor_id})
    assert resp.status_code == 201
    return resp.get_json()["id"]


def test_crud_professor(client):
    pid = criar_professor(client)
    assert client.get(f"/professores/{pid}").get_json()["nome"] == "Ana Souza"
    resp = client.put(f"/professores/{pid}", json={"materia": "Física"})
    assert resp.get_json()["materia"] == "Física"
    assert len(client.get("/professores/").get_json()) == 1
    assert client.delete(f"/professores/{pid}").status_code == 204
    assert client.get(f"/professores/{pid}").status_code == 404


def test_professor_sem_nome_retorna_422(client):
    assert client.post("/professores/", json={"idade": 30}).status_code == 422


def test_turma_exige_professor_existente(client):
    resp = client.post("/turmas/", json={"descricao": "1º A", "professor_id": 999})
    assert resp.status_code == 404


def test_aluno_exige_turma_existente(client):
    resp = client.post("/alunos/", json={"nome": "João", "turma_id": 999})
    assert resp.status_code == 404


def test_fluxo_professor_turma_aluno(client):
    tid = criar_turma(client, criar_professor(client))
    resp = client.post("/alunos/", json={
        "nome": "João", "turma_id": tid, "data_nascimento": "2010-05-20",
        "nota_primeiro_semestre": 7.5, "nota_segundo_semestre": 8.5,
    })
    assert resp.status_code == 201
    aid = resp.get_json()["id"]
    assert client.get(f"/alunos/{aid}").get_json()["data_nascimento"] == "2010-05-20"
    assert client.put(f"/alunos/{aid}", json={"turma_id": 999}).status_code == 404


def test_swagger_disponivel(client):
    assert client.get("/openapi.json").status_code == 200
