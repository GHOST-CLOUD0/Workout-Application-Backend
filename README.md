# Workout Application API

A Flask backend for recording workouts, reusable exercises, and exercise
details such as reps, sets, and duration.

## Installation

```bash
pipenv install
pipenv shell
```

## Database setup

```bash
flask --app server.app:create_app db init
flask --app server.app:create_app db migrate -m "create workout tables"
flask --app server.app:create_app db upgrade
python -m server.seed
```

## Run the API

```bash
flask --app server.app:create_app run --port 5555
```

The command above runs the API at `http://127.0.0.1:5555`.

## Data model

- **Workout** records a workout date, duration, and optional notes.
- **Exercise** stores reusable exercises, their category, and whether equipment is needed.
- **WorkoutExercise** links an exercise to a workout and records sets, reps, or duration.

## Project structure

```text
.
├── Pipfile                     # Project dependencies
├── README.md                   # Project documentation
├── migrations/                 # Alembic database migration files
└── server/
    ├── app.py                  # Flask application factory and error handlers
    ├── models.py               # SQLAlchemy models, relationships, and constraints
    ├── schemas.py              # Marshmallow schemas and request validation
    ├── seed.py                 # Repeatable sample-data script
    └── routes/
        ├── workouts.py         # Workout endpoints
        ├── exercises.py        # Exercise endpoints
        └── workout_exercises.py # Nested exercise-to-workout endpoint
```

## Endpoints

- `GET /workouts` — list workouts.
- `POST /workouts` — create a workout.
- `GET /workouts/<id>` — retrieve one workout.
- `DELETE /workouts/<id>` — delete a workout.
- `GET /exercises` — list exercises.
- `POST /exercises` — create an exercise.
- `GET /exercises/<id>` — retrieve one exercise.
- `DELETE /exercises/<id>` — delete an exercise.
- `POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` — add an exercise to a workout with sets, reps, or duration.

Single-workout and single-exercise responses include their linked
`WorkoutExercise` records.

## Example requests

Create a workout:

```json
POST /workouts
{
  "date": "2026-07-28",
  "duration_minutes": 45,
  "notes": "Full-body strength session"
}
```

Create an exercise:

```json
POST /exercises
{
  "name": "Squat",
  "category": "Strength",
  "equipment_needed": true
}
```

Add an exercise to a workout:

```json
POST /workouts/1/exercises/1/workout_exercises
{
  "sets": 3,
  "reps": 10
}
```

The nested endpoint requires at least one of `reps`, `sets`, or
`duration_seconds`.

## Responses and validation

- `200 OK` — successful `GET` or `DELETE` request.
- `201 Created` — successful `POST` request.
- `400 Bad Request` — invalid JSON or failed model/schema validation.
- `404 Not Found` — requested workout or exercise does not exist.
- `409 Conflict` — a request conflicts with existing data, such as a duplicate exercise name.

Dates cannot be in the future, workout duration must be positive, and sets,
reps, and duration values cannot be negative.
