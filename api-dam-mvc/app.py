from flask import Flask

from flask_smorest import Api

from config import Config
from extensions import db


def create_app(overrides=None):
    """Application factory: cria a API, registra os blueprints e garante as tabelas."""
    app = Flask(__name__)
    app.config.from_object(Config)
    if overrides:
        app.config.update(overrides)

    db.init_app(app)
    api = Api(app)

    from controllers.aluno_controller import bp as aluno_bp
    from controllers.professor_controller import bp as professor_bp
    from controllers.turma_controller import bp as turma_bp

    api.register_blueprint(professor_bp)
    api.register_blueprint(turma_bp)
    api.register_blueprint(aluno_bp)

    with app.app_context():
        import models  # noqa: F401  (registra os models antes do create_all)

        db.create_all()

    return app


if __name__ == "__main__":
    create_app().run(debug=True, port=5000)
