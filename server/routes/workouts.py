from typing import Any, Dict, cast

from flask import Blueprint, jsonify, request
from ..models import db, Workout
from ..schemas import workout_schema, workouts_schema

workouts_bp = Blueprint("workouts", __name__)


@workouts_bp.route("", methods=["GET"])
def list_workouts():
    """Return every workout, newest first."""
    workouts = db.session.scalars(
        db.select(Workout).order_by(Workout.date.desc())
    ).all()
    return jsonify(workouts_schema.dump(workouts)), 200

@workouts_bp.route("", methods=["POST"])
def create_workout():
    """Validate JSON input, save a new workout, and return it."""
    payload = cast(Dict[str, Any], workout_schema.load(request.get_json()))
    workout = Workout(**payload)
    db.session.add(workout)
    db.session.commit()
    return jsonify(workout_schema.dump(workout)), 201

@workouts_bp.route("/<int:workout_id>", methods=["GET"])
def get_workout(workout_id):
    """Return one workout with its nested exercise records."""
    workout = db.session.get(Workout, workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found"}), 404
    return jsonify(workout_schema.dump(workout)), 200

@workouts_bp.route("/<int:workout_id>", methods=["DELETE"])
def delete_workout(workout_id):
    """Delete a workout; relationship cascade removes its join records."""
    db.session.delete(db.get_or_404(Workout, workout_id))   
    db.session.commit()
    return jsonify({"message": f"Workout with id {workout_id} has been deleted."}), 200    
