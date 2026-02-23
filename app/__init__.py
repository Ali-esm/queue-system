from flask import Flask
from .database import db
from config import Config
from app.routes.ticket_routes import ticket_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    with app.app_context():
        db.create_all()

    # Register blueprints
    app.register_blueprint(ticket_bp)

    return app