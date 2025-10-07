# models/professor_model.py
from app import db # Importamos a instância do banco de dados (será inicializada no app.py)

class Professor(db.Model):
    # Entidade Professor
    __tablename__ = 'professor'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    idade = db.Column(db.Integer)
    materia = db.Column(db.String(100))
    observacoes = db.Column(db.Text)

    # Relacionamento One-to-Many: Um professor pode ter várias turmas
    turmas = db.relationship('Turma', backref='professor', lazy=True)

    def __repr__(self):
        return f'<Professor {self.nome}>'
    
    