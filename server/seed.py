from .app import create_app
from .models import db, Workout, Exercise, WorkoutExercise

def seed_data():
    app = create_app()
    with app.app_context():
        db.create_all()
        if db.session.scalar(db.select(Exercise.id).limit(1)) is None:
            print("Database already contains data; no seeding data needed.")
            return
        
        workout = Workout(duration_minutes=60, notes="Full body workout session")
        squat = Exercise(name="Squat", category="Strength", equipment=True)
        push_up = Exercise(name="Push-Up", category="Strength", equipment=False)
        plank = Exercise(name="Plank", category="Core", equipment=False)
        deadlift = Exercise(name="Deadlift", category="Strength", equipment=True)
        db.session.add_all([workout, squat, push_up, plank, deadlift])
        db.session.flush()
        db.session.add_all([
            WorkoutExercise(workout_id=workout.id, exercise_id=squat.id, reps=10, sets=3),
            WorkoutExercise(workout_id=workout.id, exercise_id=push_up.id, reps=15, sets=3),
            WorkoutExercise(workout_id=workout.id, exercise_id=plank.id, duration_seconds=60, sets=3),
            WorkoutExercise(workout_id=workout.id, exercise_id=deadlift.id, reps=8, sets=3)
        ])
        db.session.commit()
        print("Database seeded with initial data.")
        
if __name__ == "__main__":
    seed_data()        
