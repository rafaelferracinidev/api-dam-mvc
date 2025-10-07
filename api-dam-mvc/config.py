import os

# Define a pasta raiz do projeto, garantindo que o caminho do BD seja absoluto
BASEDIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Chave Secreta: Usada pelo Flask para segurança.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'sua-chave-secreta-forte-aqui'

    # Configuração do SQLAlchemy: Define o banco de dados SQLite.
    # O arquivo 'project.db' será criado na raiz do seu projeto.
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASEDIR, 'project.db')
    
    # Desativa o rastreamento de modificações para otimizar.
    SQLALCHEMY_TRACK_MODIFICATIONS = False