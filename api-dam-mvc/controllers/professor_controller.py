from flask.views import MethodView
from extensions import db
from flask_smorest import Blueprint, abort
from models.professor_model import Professor # Importa o Model
from schemas import ProfessorSchema, ProfessorUpdateSchema # Importa os Schemas 
from sqlalchemy.exc import IntegrityError # Para tratar erros de banco de dados

# Cria o Blueprint (que é como um módulo para o Flask-Smorest/Swagger)
bp = Blueprint("professores", __name__, url_prefix="/professores", description="Operações em Professores")

@bp.route("/")
class ProfessorList(MethodView):
    # --- Rota: GET /professores (Ler Todos) ---
    @bp.response(200, ProfessorSchema(many=True))
    def get(self):
        """Lista todos os professores cadastrados"""

        return db.session.execute(db.select(Professor)).scalars().all()

    # --- Rota: POST /professores (Criar) ---
    @bp.arguments(ProfessorSchema) # Define o Schema de entrada
    @bp.response(201, ProfessorSchema) # Define o Status de retorno e o Schema de saída
    def post(self, new_data):
        """Cria um novo professor"""

        professor = Professor(**new_data)
        
        try:
            db.session.add(professor)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            abort(400, message="Erro: Os dados fornecidos são inválidos ou incompletos.")

        return professor

@bp.route("/<int:professor_id>")
class ProfessorResource(MethodView):
    # --- Rota: GET /professores/<id> (Ler Único) ---
    @bp.response(200, ProfessorSchema)
    def get(self, professor_id):
        """Retorna um professor pelo ID"""

        professor = db.get_or_404(Professor, professor_id, description="Professor não encontrado.")
        return professor

    # --- Rota: PUT /professores/<id> (Atualizar) ---
    @bp.arguments(ProfessorUpdateSchema) # Opcional usar o UpdateSchema
    @bp.response(200, ProfessorSchema)
    def put(self, update_data, professor_id):
        """Atualiza os dados de um professor existente"""

        professor = db.get_or_404(Professor, professor_id, description="Professor não encontrado para atualização.")
        
        # Atualiza apenas os campos fornecidos no JSON
        for key, value in update_data.items():
            setattr(professor, key, value)
            
        db.session.commit()
        return professor

    # --- Rota: DELETE /professores/<id> (Deletar) ---
    @bp.response(204) # Retorna Status 204 (No Content)
    def delete(self, professor_id):
        """Deleta um professor pelo ID"""

        professor = db.get_or_404(Professor, professor_id, description="Professor não encontrado para exclusão.")
        
        db.session.delete(professor)
        db.session.commit()
        return {} # Retorna um corpo vazio com o status 204