from flask import Flask
from config import Config
from app.extensions import db, login_manager, mail
from app.core.logging import setup_logging


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Logs
    setup_logging()

    # Extensions
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)

    # Blueprints (IMPORT ICI, PAS EN HAUT)
    from app.routes.devis import devis_bp
    from app.routes.paiement import paiement_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.export import export_bp

    app.register_blueprint(devis_bp)
    app.register_blueprint(paiement_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(export_bp)

    return app
