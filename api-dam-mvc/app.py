from flask import Flask		
from flask_sqlalchemy import SQLAlchemy		
from flask_smorest import Api # Importa para o Swagger/OpenAPI		
from config import Config

db = SQLAlchemy()
api = Api()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config["API_TITLE"] = "API DAM - Professores, Turmas e Alunos"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.3"
    app.config["OPENAPI_URL_PREFIX"] = "/"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui" # Rota para a interface do Swagger
    app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

    db.init_app(app)
    api.init_app(app)
    from controllers.professor_controller import bp as professor_bp
    from controllers.turma_controller import bp as turma_bp
    from controllers.aluno_controller import bp as aluno_bp
    
    api.register_blueprint(professor_bp)
    api.register_blueprint(turma_bp)
    api.register_blueprint(aluno_bp)

    return app

if __name__ == '__main__':
    app = create_app()

    with app.app_context():
        from models.professor_model import Professor
        from models.turma_model import Turma
        from models.aluno_model import Aluno
        print("Criando tabelas no banco de dados SQLite...")
        db.create_all()
        print("Tabelas criadas ou já existentes.")

    app.run(debug=True, port=5000)