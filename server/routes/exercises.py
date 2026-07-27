from typing import Any, Dict, cast

from flask import Blueprint, jsonify, request
from ..models import db, Exercise
from ..schemas import exercise_schema, exercises_schema

exercises_bp = Blueprint("exercises", __name__)


@exercises_bp.route("", methods=["GET"])
def list_exercises():
    """Return every reusable exercise."""
    exercises = Exercise.query.all()
    return jsonify(exercises_schema.dump(exercises)), 200

@exercises_bp.route("", methods=["POST"])
def create_exercise():
    """Validate JSON input, save a new exercise, and return it."""
    payload = cast(Dict[str, Any], exercise_schema.load(request.get_json()))
    exercise = Exercise(**payload)
    db.session.add(exercise)
    db.session.commit()
    return jsonify(exercise_schema.dump(exercise)), 201

@exercises_bp.route("/<int:exercise_id>", methods=["GET"])
def get_exercise(exercise_id):
    """Return one exercise with its linked workouts."""
    exercise = Exercise.query.get_or_404(exercise_id)
    return jsonify(exercise_schema.dump(exercise)), 200

@exercises_bp.route("/<int:exercise_id>", methods=["DELETE"])
def delete_exercise(exercise_id):
    """Delete an exercise; relationship cascade removes its join records."""
    exercise = Exercise.query.get_or_404(exercise_id)
    db.session.delete(exercise)
    db.session.commit()
    return jsonify({"message": f"Exercise with id {exercise_id} has been deleted."}), 200
