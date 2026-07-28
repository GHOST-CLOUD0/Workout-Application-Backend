from datetime import date

from marshmallow import Schema, ValidationError, fields, validate, validates, validates_schema


class ExerciseSummarySchema(Schema):
    """Small exercise representation used inside nested responses."""
    id = fields.Int(dump_only=True)
    name = fields.Str(dump_only=True)
    category = fields.Str(dump_only=True)
    equipment_needed = fields.Bool(dump_only=True)


class WorkoutSummarySchema(Schema):
    """Small workout representation used inside nested responses."""
    id = fields.Int(dump_only=True)
    date = fields.Date(dump_only=True)
    duration_minutes = fields.Int(dump_only=True)
    notes = fields.Str(dump_only=True, allow_none=True)


class WorkoutExerciseSchema(Schema):
    """Validate and serialize the workout-to-exercise join data."""
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True, validate=validate.Range(min=1))
    exercise_id = fields.Int(required=True, validate=validate.Range(min=1))
    reps = fields.Int(allow_none=True, validate=validate.Range(min=0))
    sets = fields.Int(allow_none=True, validate=validate.Range(min=0))
    duration_seconds = fields.Int(allow_none=True, validate=validate.Range(min=0))
    workout = fields.Nested(WorkoutSummarySchema, dump_only=True)
    exercise = fields.Nested(ExerciseSummarySchema, dump_only=True)

    @validates_schema
    def validate_activity_data(self, data, **kwargs):
        """Require at least one way to measure the exercise activity."""
        values = (data.get("reps"), data.get("sets"), data.get("duration_seconds"))
        if all(value is None for value in values):
            raise ValidationError(
                "Provide reps, sets, or duration_seconds.",
                field_name="_schema",
            )


class WorkoutSchema(Schema):
    """Validate workout requests and include linked exercises in responses."""
    id = fields.Int(dump_only=True)
    date = fields.Date(load_default=date.today)
    duration_minutes = fields.Int(required=True, validate=validate.Range(min=1))
    notes = fields.Str(allow_none=True)
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)

    @validates("date")
    def validate_date(self, value, **kwargs):
        """Prevent records for dates that have not happened yet."""
        if value > date.today():
            raise ValidationError("Date cannot be in the future.")


class ExerciseSchema(Schema):
    """Validate exercise requests and include linked workouts in responses."""
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=3, max=120))
    category = fields.Str(required=True, validate=validate.Length(min=1, max=80))
    equipment_needed = fields.Bool(required=True)
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)

    @validates("name")
    def validate_name(self, value, **kwargs):
        """Reject names containing only whitespace."""
        if not value.strip():
            raise ValidationError("Exercise name cannot be empty.")

    @validates("category")
    def validate_category(self, value, **kwargs):
        """Reject categories containing only whitespace."""
        if not value.strip():
            raise ValidationError("Category cannot be empty.")


# Reusable schema instances for one record and a collection of records.
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
