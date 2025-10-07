# models/turma_model.py
from app import db

class Turma(db.Model):
    # Entidade Turma
    __tablename__ = 'turma'
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(100), nullable=False)
    ativo = db.Column(db.Boolean, default=True)

    # Chave Estrangeira (FK) para Professor (One-to-Many)
    # [cite_start]Relaciona-se com Professor(id) [cite: 10]
    professor_id = db.Column(db.Integer, db.ForeignKey('professor.id'), nullable=False)

    # Relacionamento One-to-Many: Uma turma pode ter vários alunos
    alunos = db.relationship('Aluno', backref='turma', lazy=True)

    def __repr__(self):
        return f'<Turma {self.descricao}>'