from marshmallow import Schema, fields, validates, ValidationError

class ExerciseSchema(Schema):
    id = fields.int(dump_only=True)
    name = fields.str(required=True)
    category = fields.str(required=True)
    equipment = fields.str(required=True)
    
    @validates("name")
    def validate_name(self, value):
        if not value:
            raise ValidationError("Exercise name cannot be empty.")
        if len(value) < 3:
            raise ValidationError("Exercise name must be at least 3 characters long.")
        
    @validates("category")
    def validate_category(self, value):
        if not value:
            raise ValidationError("Category cannot be empty.")
        
class WorkoutSchema(Schema):
    id = fields.int(dump_only=True)
    workout_name = fields.str(required=True)
    exercise_name = fields.str(required=True)
    reps = fields.int()
    sets = fields.int()
    duration_seconds = fields.int()
    
    @validates("reps")
    def validate_reps(self, value):
        if value is not None and value < 0:
            raise ValidationError("Reps must be a non-negative integer.")
        
    @validates("sets")
    def validate_sets(self, value):
        if value is not None and value < 0:
            raise ValidationError("Sets must be a non-negative integer.")
    
    @validates("duration_seconds")
    def validate_duration_seconds(self, value):
        if value is not None and value < 0:
            raise ValidationError("Duration must be a non-negative integer.")
        
    @validates("workout_name")
    def validate_workout_name(self, value):
        if not any([self.context.get("reps"), self.context.get("sets"), self.context.get("duration_seconds")]):
            raise ValidationError("At least one of reps, sets, or duration_seconds must be provided.")