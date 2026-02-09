from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from config import Config
from datetime import datetime
from zoneinfo import ZoneInfo

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Por favor, faça login para acessar esta página.'
login_manager.login_message_category = 'info'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)

    from app.controllers.auth_controller import auth_bp
    from app.controllers.main_controller import main_bp
    from app.controllers.professor_controller import professor_bp
    from app.controllers.aluno_controller import aluno_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(professor_bp, url_prefix='/professor')
    app.register_blueprint(aluno_bp, url_prefix='/aluno')

    @app.template_filter('data_brasil')
    def data_brasil_filter(dt):
        if dt is None:
            return ""
        # Se a data não tiver fuso horário (banco antigo), define como UTC
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=ZoneInfo("UTC"))
        
        # Converte para o horário de São Paulo
        dt_brasil = dt.astimezone(ZoneInfo("America/Sao_Paulo"))
        return dt_brasil.strftime('%d/%m/%Y %H:%M')

    return app
