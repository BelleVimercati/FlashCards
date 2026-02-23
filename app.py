"""Inicializa a aplicação Flask e cria o banco de dados se ele não existir."""

from flask import Flask
from extensions import db
from flasgger import Swagger
from routes.deck_routes import deck_bp
from routes.flashcards_routes import flashcard_bp

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///flashcards.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    app.register_blueprint(deck_bp)
    app.register_blueprint(flashcard_bp)

    Swagger(app)

    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
