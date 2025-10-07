from flask.views import MethodView
from flask_smorest import Blueprint
from models.turma_model import Turma
from models.professor_model import Professor # Necessário para checar a FK
from schemas import TurmaSchema
from sqlalchemy.exc import IntegrityError

# Define o Blueprint (o módulo de rotas)
bp = Blueprint("turmas", __name__, url_prefix="/turmas", description="Operações em Turmas")

@bp.route("/")
class TurmaList(MethodView):
    # GET /turmas (Listar Todos)
    @bp.response(200, TurmaSchema(many=True))
    def get(self):
        """Lista todas as turmas cadastradas"""
        from app import db
        return db.session.execute(db.select(Turma)).scalars().all()

    # POST /turmas (Criar)
    @bp.arguments(TurmaSchema)
    @bp.response(201, TurmaSchema)
    def post(self, new_data):
        """Cria uma nova turma"""
        from app import db
        # Validação da Chave Estrangeira
        if not db.session.get(Professor, new_data.get('professor_id')):
            bp.abort(404, message=f"Professor com ID {new_data.get('professor_id')} não encontrado.")

        turma = Turma(**new_data)
        
        try:
            db.session.add(turma)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            bp.abort(400, message="Erro de integridade. Verifique campos obrigatórios ou FKs.")

        return turma

@bp.route("/<int:turma_id>")
class TurmaResource(MethodView):
    # GET /turmas/<id> (Ler Único)
    @bp.response(200, TurmaSchema)
    def get(self, turma_id):
        """Retorna uma turma pelo ID"""
        from app import db
        turma = db.get_or_404(Turma, turma_id, description="Turma não encontrada.")
        return turma

    # PUT /turmas/<id> (Atualizar)
    @bp.arguments(TurmaSchema(partial=True))
    @bp.response(200, TurmaSchema)
    def put(self, update_data, turma_id):
        """Atualiza os dados de uma turma existente"""
        from app import db
        turma = db.get_or_404(Turma, turma_id, description="Turma não encontrada para atualização.")
        
        # Validação da Chave Estrangeira
        if 'professor_id' in update_data and not db.session.get(Professor, update_data['professor_id']):
            bp.abort(404, message=f"Professor com ID {update_data['professor_id']} não encontrado.")

        for key, value in update_data.items():
            setattr(turma, key, value)
            
        db.session.commit()
        return turma

    # DELETE /turmas/<id> (Deletar)
    @bp.response(204)
    def delete(self, turma_id):
        """Deleta uma turma pelo ID"""
        from app import db
        turma = db.get_or_404(Turma, turma_id, description="Turma não encontrada para exclusão.")
        
        db.session.delete(turma)
        db.session.commit()
        return {}