from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from datetime import date

db = SQLAlchemy()

class Exercise(db.Model):
    __tablename__ = "exercises"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.string, nullable=False, unique=True)
    category = db.Column(db.string, nullable=False)
    equipment = db.Column(db.Boolean, nullable=False)

    workout_exercises = db.relationship("WorkoutExercise", back_populates="exercise")
    
    @validates("name")
    def validate_name(self, key, value):
        if not value:
            raise ValueError("Exercise name cannot be empty.")
        if len(value) < 3:
            raise ValueError("Exercise name must be at least 3 characters long.")
        return value
    
    @validates("category")
    def validate_category(self, key, value):
        if not value:
            raise ValueError("Category cannot be empty.")
        return value
    
class Workout(db.Model):
    __tablename__ = "workouts"
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=date.today)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)
    
    workout_exercises = db.relationship("WorkoutExercise", back_populates="workout")
    
    @validates("duration_minutes")
    def validate_duration_minutes(self, key, value):
        if value is not None and value <= 0:
            raise ValueError("Duration must be a greater than 0.")
        return value
    
    @validates("date")
    def validate_date(self, key, value):
        if value is None:
            raise ValueError("Date cannot be empty.")
        if value > date.today():
            raise ValueError("Date cannot be in the future.")
        return value
    
class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"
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
        if value is not None and value < 0:
            raise ValueError("Reps must be a non-negative integer.")
        return value
    
    @validates("sets")
    def validate_sets(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Sets must be a non-negative integer.")
        return value
    
    @validates("duration_seconds")
    def validate_duration_seconds(self, key, value):
        if value is not None and value < 0:
            raise ValueError("Duration must be a non-negative integer.")
        return value    