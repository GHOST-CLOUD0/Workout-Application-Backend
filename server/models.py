from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint
from datetime import date

db = SQLAlchemy()


class Exercise(db.Model):
    """A reusable exercise that can belong to many workouts."""
    __tablename__ = "exercises"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    category = db.Column(db.String(80), nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False)

    # Delete join records automatically when an exercise is deleted.
    workout_exercises = db.relationship(
        "WorkoutExercise", back_populates="exercise", cascade="all, delete-orphan"
    )
    # Provide read-only access to workouts through the join table.
    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        viewonly=True,
    )

    @validates("name")
    def validate_name(self, key, value):
        """Reject missing or very short exercise names."""
        if not value:
            raise ValueError("Exercise name cannot be empty.")
        if len(value) < 3:
            raise ValueError("Exercise name must be at least 3 characters long.")
        return value

    @validates("category")
    def validate_category(self, key, value):
        """Require every exercise to have a category."""
        if not value:
            raise ValueError("Category cannot be empty.")
        return value

class Workout(db.Model):
    """A training session containing one or more exercises."""
    __tablename__ = "workouts"
    # Enforce a positive workout duration at the database level.
    __table_args__ = (
        CheckConstraint("duration_minutes > 0", name="check_workout_duration_positive"),
    )
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=date.today)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    # Delete join records automatically when a workout is deleted.
    workout_exercises = db.relationship(
        "WorkoutExercise", back_populates="workout", cascade="all, delete-orphan"
    )
    # Provide read-only access to exercises through the join table.
    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        back_populates="workouts",
        viewonly=True,
    )

    @validates("duration_minutes")
    def validate_duration_minutes(self, key, value):
        """Reject zero or negative workout durations."""
        if value is not None and value <= 0:
            raise ValueError("Duration must be a greater than 0.")
        return value

    @validates("date")
    def validate_date(self, key, value):
        """Reject missing dates and dates in the future."""
        if value is None:
            raise ValueError("Date cannot be empty.")
        if value > date.today():
            raise ValueError("Date cannot be in the future.")
        return value

class WorkoutExercise(db.Model):
    """Join model that records how an exercise was performed in a workout."""
    __tablename__ = "workout_exercises"
    # Keep optional performance values non-negative in the database.
    __table_args__ = (
        CheckConstraint("reps IS NULL OR reps >= 0", name="check_reps_non_negative"),
        CheckConstraint("sets IS NULL OR sets >= 0", name="check_sets_non_negative"),
        CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds >= 0",
            name="check_duration_seconds_non_negative",
        ),
    )
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")

    @validates("reps")
    def validate_reps(self, key, value):
        """Reject negative repetition counts."""
        if value is not None and value < 0:
            raise ValueError("Reps must be a non-negative integer.")
        return value

    @validates("sets")
    def validate_sets(self, key, value):
        """Reject negative set counts."""
        if value is not None and value < 0:
            raise ValueError("Sets must be a non-negative integer.")
        return value

    @validates("duration_seconds")
    def validate_duration_seconds(self, key, value):
        """Reject negative exercise durations."""
        if value is not None and value < 0:
            raise ValueError("Duration must be a non-negative integer.")
        return value
