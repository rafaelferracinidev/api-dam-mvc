from flask.views import MethodView
from flask_smorest import Blueprint
from models.professor_model import Professor # Importa o Model
from schemas import ProfessorSchema, ProfessorUpdateSchema # Importa os Schemas 
from sqlalchemy.exc import IntegrityError # Para tratar erros de banco de dados

# Cria o Blueprint (que é como um módulo para o Flask-Smorest/Swagger)
bp = Blueprint("professores", __name__, url_prefix="/professores", description="Operações em Professores")

@bp.route("/")
class ProfessorList(MethodView):
    # --- Rota: GET /professores (Ler Todos) [cite: 3] ---
    @bp.response(200, ProfessorSchema(many=True))
    def get(self):
        """Lista todos os professores cadastrados"""
        from app import db
        return Professor.query.all()

    # --- Rota: POST /professores (Criar) [cite: 3] ---
    @bp.arguments(ProfessorSchema) # Define o Schema de entrada
    @bp.response(201, ProfessorSchema) # Define o Status de retorno e o Schema de saída
    def post(self, new_data):
        """Cria um novo professor"""
        from app import db
        professor = Professor(**new_data)
        
        try:
            db.session.add(professor)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            bp.abort(400, message="Erro: Os dados fornecidos são inválidos ou incompletos.")

        return professor

@bp.route("/<int:professor_id>")
class Professor(MethodView):
    # --- Rota: GET /professores/<id> (Ler Único) [cite: 3] ---
    @bp.response(200, ProfessorSchema)
    def get(self, professor_id):
        """Retorna um professor pelo ID"""
        from app import db
        professor = Professor.query.get_or_404(professor_id, description="Professor não encontrado.")
        return professor

    # --- Rota: PUT /professores/<id> (Atualizar) [cite: 3] ---
    @bp.arguments(ProfessorUpdateSchema) # Opcional usar o UpdateSchema
    @bp.response(200, ProfessorSchema)
    def put(self, update_data, professor_id):
        """Atualiza os dados de um professor existente"""
        from app import db
        professor = Professor.query.get_or_404(professor_id, description="Professor não encontrado para atualização.")
        
        # Atualiza apenas os campos fornecidos no JSON
        for key, value in update_data.items():
            setattr(professor, key, value)
            
        db.session.commit()
        return professor

    # --- Rota: DELETE /professores/<id> (Deletar) [cite: 3] ---
    @bp.response(204) # Retorna Status 204 (No Content)
    def delete(self, professor_id):
        """Deleta um professor pelo ID"""
        from app import db
        professor = Professor.query.get_or_404(professor_id, description="Professor não encontrado para exclusão.")
        
        db.session.delete(professor)
        db.session.commit()
        return {} # Retorna um corpo vazio com o status 204