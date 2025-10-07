# models/aluno_model.py
from app import db
from sqlalchemy import Date # Importa para o tipo Date

class Aluno(db.Model):
    # Entidade Aluno
    __tablename__ = 'aluno'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    idade = db.Column(db.Integer)
    data_nascimento = db.Column(db.Date) # Tipo DATE
    nota_primeiro_semestre = db.Column(db.Float)
    nota_segundo_semestre = db.Column(db.Float)
    media_final = db.Column(db.Float)

    # Chave Estrangeira (FK) para Turma (One-to-Many)
    # [cite_start]Relaciona-se com Turma(id) [cite: 10]
    turma_id = db.Column(db.Integer, db.ForeignKey('turma.id'), nullable=False)

    def __repr__(self):
        return f'<Aluno {self.nome}>'