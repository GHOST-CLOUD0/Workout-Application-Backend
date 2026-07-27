from typing import Any, Dict, cast

from flask import Blueprint, jsonify, request

from ..models import Exercise, Workout, WorkoutExercise, db
from ..schemas import workout_exercise_schema

workout_exercises_bp = Blueprint("workout_exercises", __name__)


@workout_exercises_bp.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"],
)
def add_exercise_to_workout(workout_id, exercise_id):
    """Add an existing exercise to an existing workout with activity data."""
    workout = db.session.get(Workout, workout_id)
    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    exercise = db.session.get(Exercise, exercise_id)
    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    # Confirm that the request is an object before adding URL-derived IDs.
    data = request.get_json()
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    # Load performance data while taking workout/exercise IDs from the URL.
    payload = cast(
        Dict[str, Any],
        workout_exercise_schema.load(
            {**data, "workout_id": workout_id, "exercise_id": exercise_id}
        ),
    )
    record = WorkoutExercise(**payload)
    db.session.add(record)
    db.session.commit()
    return jsonify(workout_exercise_schema.dump(record)), 201
