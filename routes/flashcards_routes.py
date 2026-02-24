"""Para criar as rotas e fazer com que elas apareçam na documentação do Swagger, é necessário definir as rotas usando o Blueprint do Flask e adicionar as anotações de documentação usando a sintaxe do Flasgger."""

from flask import Blueprint, request, jsonify
from extensions import db
from models import Flashcard

flashcard_bp = Blueprint("flashcard", __name__, url_prefix="/flashcards")


@flashcard_bp.route("/", methods=["POST"])
def create_flashcard():
    """
    Create a new flashcard
    ---
    tags:
      - Flashcards
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - question
            - answer
            - difficulty
          properties:
            question:
              type: string
              example: what is the capital of France?
            answer:
              type: string
              example: Paris
            difficulty:
              type: integer
              example: 1
            deck_id:
              type: integer
              example: 1
    responses:
      201:
        description: Flashcard created successfully
    """

    data = request.json

    new_flshcard = Flashcard(
        question=data["question"],
        answer=data["answer"],
        difficulty=data["difficulty"],
        deck_id=data["deck_id"],
    )

    db.session.add(new_flshcard)
    db.session.commit()

    return (
        jsonify(
            {
                "message": "Flashcard created successfully",
                "flashcard_id": new_flshcard.id,
            }
        ),
        201,
    )


@flashcard_bp.route("/", methods=["GET"])
def list_flashcards():
    """
    List all flashcards
    ---
    tags:
      - Flashcards
    requestBody:
      required: true
      content:
        application/json:
          schema:
            type: object
    responses:
      200:
        description: Flashcards listed successfully
    """

    flashcards = Flashcard.query.all()

    result = [
        {
            "id": flashcard.id,
            "question": flashcard.question,
            "answer": flashcard.answer,
            "difficulty": flashcard.difficulty,
            "deck_id": flashcard.deck_id,
        }
        for flashcard in flashcards
    ]

    return jsonify(result), 200

@flashcard_bp.route("/<int:id>", methods=["GET"])
def get_flashcard(id):
    """
    Get a flashcard by ID
    ---
    tags:
      - Flashcards
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID of the flashcard
    responses:
      200:
        description: Flashcard retrieved successfully
      404:
        description: Flashcard not found
    """

    flashcard = Flashcard.query.get(id)
    if not flashcard:
        return jsonify({"message": "Flashcard not found"}), 404

    return jsonify({
        "id": flashcard.id,
        "question": flashcard.question,
        "answer": flashcard.answer,
        "difficulty": flashcard.difficulty,
        "deck_id": flashcard.deck_id
    }), 200

@flashcard_bp.route("/<int:id>", methods=["DELETE"])
def delete_flashcard(id):
    """
    Delete a flashcard
    ---
    tags:
      - Flashcards
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID of the flashcard
    responses:
      200:
        description: Flashcard deleted successfully
      404:
        description: Flashcard not found
    """

    flashcard = Flashcard.query.get(id)

    if not flashcard:
        return jsonify({"message": "Flashcard not found"}), 404

    db.session.delete(flashcard)
    db.session.commit()

    return jsonify({"message": "Flashcard deleted successfully"}), 200

@flashcard_bp.route("/<int:id>", methods=["PATCH"])
def update_flashcard(id):
    """
    Update a flashcard
    ---
    tags:
      - Flashcards
    parameters:
      - name: flashcard_id
        in: path
        type: integer
        required: true
        description: ID of the flashcard
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            question:
              type: string
              example: Updated question
            answer:
              type: string
              example: Updated answer
            difficulty:
              type: integer
              example: 2
    responses:
      200:
        description: Flashcard updated successfully
      404:
        description: Flashcard not found
    """

    flashcard = Flashcard.query.get(id)

    if not flashcard:
        return jsonify({"message": "Flashcard not found"}), 404

    data = request.json

    if "question" in data:
        flashcard.question = data["question"]
    if "answer" in data:
        flashcard.answer = data["answer"]
    if "difficulty" in data:
        flashcard.difficulty = data["difficulty"]

    db.session.commit()

    return jsonify({
        "message": "Flashcard updated successfully",
        "flashcard": {
            "id": flashcard.id,
            "question": flashcard.question,
            "answer": flashcard.answer,
            "difficulty": flashcard.difficulty,
        }
    }), 200


@flashcard_bp.route('/<int:difficulty>/<int:deck_id>', methods=['GET'])
def get_flashcards_by_difficulty_and_deck(difficulty, deck_id):
    """
    Get flashcards by difficulty and deck ID
    ---
    tags:
      - Flashcards
    parameters:
      - name: difficulty
        in: path
        type: integer
        required: true
        description: Difficulty level of the flashcards
      - name: deck_id
        in: path
        type: integer
        required: true
        description: ID of the deck the flashcards belong to
    responses:
      200:
        description: Flashcards retrieved successfully
      404:
        description: No flashcards found for the given difficulty and deck ID
    """
    flashcards = Flashcard.query.filter_by(difficulty=difficulty, deck_id=deck_id).all()

    if not flashcards:
        return jsonify({"message": "No flashcards found for the given difficulty and deck ID"}), 404

    result = [
        {
            "id": flashcard.id,
            "question": flashcard.question,
            "answer": flashcard.answer,
            "difficulty": flashcard.difficulty,
            "deck_id": flashcard.deck_id,
        }
        for flashcard in flashcards
    ]

    return jsonify(result), 200