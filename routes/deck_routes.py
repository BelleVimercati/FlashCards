""" Deck Routes"""
from flask import Blueprint, request, jsonify
from extensions import db
from models import Deck

deck_bp = Blueprint('deck', __name__, url_prefix='/decks')

@deck_bp.route('/', methods=['POST'])
def create_deck():
    """
    Create a new Desk
    ---
    tags:
      - Decks
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - name
            - description
          properties:
            name:
              type: string
              example: French Capitals
            description:
              type: string
              example: Paris
    responses:
      201:
        description: Deck created successfully
    """

    data = request.json

    new_deck = Deck(
        name = data['name'],
        description = data['description']
    )

    db.session.add(new_deck)
    db.session.commit()

    return jsonify({'message': 'Deck created successfully', 'deck_id': new_deck.id}), 201


@deck_bp.route('/', methods=['GET'])
def list_decks():
    """
    List all decks
    ---
    tags:
      - Decks
    requestBody:
      required: true
      content:
        application/json:
          schema:
            type: object
    responses:
      200:
        description: Decks listed successfully
    """
        
    decks = Deck.query.all()

    result = [
        {
            'id': deck.id,
            'name': deck.name,
            'description': deck.description,
        } for deck in decks
    ]

    return jsonify(result), 200

@deck_bp.route('/<int:deck_id>/flashcards', methods=['GET'])
def get_deck(deck_id):
    """
    Get all flashcards from a deck
    ---
    tags:
      - Decks
    parameters:
      - name: deck_id
        in: path
        type: integer
        required: true
        description: ID of the deck
    responses:
      200:
        description: Flashcards retrieved successfully
      404:
        description: Deck not found
    """

    deck = Deck.query.get(deck_id)
    if not deck:
        return jsonify({'message': 'Deck not found'}), 404

    flashcards = [
        {
            'id': flashcard.id,
            'question': flashcard.question,
            'answer': flashcard.answer,
            'difficulty': flashcard.difficulty
        } for flashcard in deck.flashcards
    ]

    return jsonify({
        'name': deck.name,
        'description': deck.description,
        'flashcards': flashcards
    }), 200

@deck_bp.route('/<int:deck_id>', methods=['DELETE'])
def delete_deck(deck_id):
    """
    Delete a deck and its flashcards
    ---
    tags:
      - Decks
    parameters:
      - name: deck_id
        in: path
        type: integer
        required: true
        description: ID of the deck
    responses:
      200:
        description: Deck deleted successfully
      404:
        description: Deck not found
    """

    deck = Deck.query.get(deck_id)

    if not deck:
        return jsonify({'message': 'Deck not found'}), 404
    
    db.session.delete(deck)
    db.session.commit()

    return jsonify({'message': 'Deck deleted successfully'}), 200

@deck_bp.route('/<int:deck_id>', methods=['PATCH'])
def update_deck(deck_id):
    """
    Update a deck
    ---
    tags:
      - Decks
    parameters:
      - name: deck_id
        in: path
        type: integer
        required: true
        description: ID of the deck
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
              example: Updated French Capitals
            description:
              type: string
              example: Updated description of French Capitals deck.
    responses:
      200:
        description: Deck updated successfully
      404:
        description: Deck not found
    """

    deck = Deck.query.get(deck_id)

    if not deck:
        return jsonify({'message': 'Deck not found'}), 404

    data = request.json

    if "name" in data:
        deck.name = data["name"]
    if "description" in data:
        deck.description = data["description"]

    db.session.commit()

    return jsonify({
        "message": "Deck updated successfully",
        "deck": {
            "id": deck.id,
            "name": deck.name,
            "description": deck.description,
        }
    }), 200