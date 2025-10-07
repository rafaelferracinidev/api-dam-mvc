from flask.views import MethodView
from flask_smorest import Blueprint
from models.aluno_model import Aluno
from models.turma_model import Turma # Necessário para checar a FK
from schemas import AlunoSchema
from sqlalchemy.exc import IntegrityError

# Define o Blueprint (o módulo de rotas)
bp = Blueprint("alunos", __name__, url_prefix="/alunos", description="Operações em Alunos")

@bp.route("/")
class AlunoList(MethodView):
    # GET /alunos (Listar Todos)
    @bp.response(200, AlunoSchema(many=True))
    def get(self):
        """Lista todos os alunos cadastrados"""
        from app import db
        return db.session.execute(db.select(Aluno)).scalars().all()

    # POST /alunos (Criar)
    @bp.arguments(AlunoSchema)
    @bp.response(201, AlunoSchema)
    def post(self, new_data):
        """Cria um novo aluno"""
        from app import db
        # Validação da Chave Estrangeira
        if not db.session.get(Turma, new_data.get('turma_id')):
            bp.abort(404, message=f"Turma com ID {new_data.get('turma_id')} não encontrada.")

        aluno = Aluno(**new_data)
        
        try:
            db.session.add(aluno)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            bp.abort(400, message="Erro de integridade. Verifique campos obrigatórios ou FKs.")

        return aluno

@bp.route("/<int:aluno_id>")
class AlunoResource(MethodView):
    # GET /alunos/<id> (Ler Único)
    @bp.response(200, AlunoSchema)
    def get(self, aluno_id):
        """Retorna um aluno pelo ID"""
        from app import db
        aluno = db.get_or_404(Aluno, aluno_id, description="Aluno não encontrado.")
        return aluno

    # PUT /alunos/<id> (Atualizar)
    @bp.arguments(AlunoSchema(partial=True))
    @bp.response(200, AlunoSchema)
    def put(self, update_data, aluno_id):
        """Atualiza os dados de um aluno existente"""
        from app import db
        aluno = db.get_or_404(Aluno, aluno_id, description="Aluno não encontrado para atualização.")
        
        # Validação da Chave Estrangeira
        if 'turma_id' in update_data and not db.session.get(Turma, update_data['turma_id']):
            bp.abort(404, message=f"Turma com ID {update_data['turma_id']} não encontrada.")

        for key, value in update_data.items():
            setattr(aluno, key, value)
            
        db.session.commit()
        return aluno

    # DELETE /alunos/<id> (Deletar)
    @bp.response(204)
    def delete(self, aluno_id):
        """Deleta um aluno pelo ID"""
        from app import db
        aluno = db.get_or_404(Aluno, aluno_id, description="Aluno não encontrado para exclusão.")
        
        db.session.delete(aluno)
        db.session.commit()
        return {}