from .app import create_app
from .models import db, Workout, Exercise, WorkoutExercise

def seed_data():
    """Reset the database and add predictable sample workout data."""
    app = create_app()
    with app.app_context():
        # Delete child records first so foreign-key relationships remain valid.
        db.session.query(WorkoutExercise).delete()
        db.session.query(Workout).delete()
        db.session.query(Exercise).delete()

        # Create two workouts and four reusable exercises.
        workout = Workout()
        workout.duration_minutes = 60
        workout.notes = "Full body workout session"

        cardio_workout = Workout()
        cardio_workout.duration_minutes = 30
        cardio_workout.notes = "Cardio and core session"

        squat = Exercise()
        squat.name = "Squat"
        squat.category = "Strength"
        squat.equipment_needed = True

        push_up = Exercise()
        push_up.name = "Push-Up"
        push_up.category = "Strength"
        push_up.equipment_needed = False

        plank = Exercise()
        plank.name = "Plank"
        plank.category = "Core"
        plank.equipment_needed = False

        deadlift = Exercise()
        deadlift.name = "Deadlift"
        deadlift.category = "Strength"
        deadlift.equipment_needed = True
        # Save parents first so SQLAlchemy assigns their primary-key values.
        db.session.add_all([
            workout, cardio_workout, squat, push_up, plank, deadlift
        ])
        db.session.flush()
        # Link each exercise to a workout with its performance details.
        squat_record = WorkoutExercise()
        squat_record.workout_id = workout.id
        squat_record.exercise_id = squat.id
        squat_record.reps = 10
        squat_record.sets = 3

        push_up_record = WorkoutExercise()
        push_up_record.workout_id = workout.id
        push_up_record.exercise_id = push_up.id
        push_up_record.reps = 15
        push_up_record.sets = 3

        plank_record = WorkoutExercise()
        plank_record.workout_id = workout.id
        plank_record.exercise_id = plank.id
        plank_record.duration_seconds = 60
        plank_record.sets = 3

        deadlift_record = WorkoutExercise()
        deadlift_record.workout_id = workout.id
        deadlift_record.exercise_id = deadlift.id
        deadlift_record.reps = 8
        deadlift_record.sets = 3

        cardio_record = WorkoutExercise()
        cardio_record.workout_id = cardio_workout.id
        cardio_record.exercise_id = plank.id
        cardio_record.duration_seconds = 90

        cardio_push_up_record = WorkoutExercise()
        cardio_push_up_record.workout_id = cardio_workout.id
        cardio_push_up_record.exercise_id = push_up.id
        cardio_push_up_record.reps = 12
        cardio_push_up_record.sets = 2

        # Save all join records, then make the reset-and-seed operation permanent.
        db.session.add_all([
            squat_record, push_up_record, plank_record, deadlift_record,
            cardio_record, cardio_push_up_record,
        ])
        db.session.commit()
        print("Database seeded with initial data.")

if __name__ == "__main__":
    # Allow `python -m server.seed` to populate the local database.
    seed_data()
