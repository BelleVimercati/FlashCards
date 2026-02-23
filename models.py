""" Cria as classes de modelo para os decks e flashcards, definindo a estrutura do banco de dados e as relações entre as entidades. """

from extensions import db
from datetime import datetime

class Deck(db.Model):
    __tablename__ = 'decks'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    flashcards = db.relationship('Flashcard', backref='deck', cascade='all, delete-orphan', lazy=True)


class Flashcard(db.Model):
    __tablename__ = 'flashcards'

    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.String(255), nullable=False)
    answer = db.Column(db.String(255), nullable=False)
    difficulty = db.Column(db.Integer)

    deck_id = db.Column(db.Integer, db.ForeignKey('decks.id'), nullable=False)