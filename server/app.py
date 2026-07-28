from flask import Flask,jsonify
from flask_migrate import Migrate
from sqlalchemy.exc import IntegrityError as integrityError
from marshmallow import ValidationError

from .models import db
from .routes.workouts import workouts_bp
from .routes.exercises import exercises_bp
from .routes.workout_exercises import workout_exercises_bp

def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    # Store the SQLite database inside Flask's instance folder.
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Connect SQLAlchemy and Alembic migrations to this application.
    db.init_app(app)
    migrate = Migrate(app, db)

    # Group related endpoint routes under their URL prefixes.
    app.register_blueprint(workouts_bp, url_prefix="/workouts")
    app.register_blueprint(exercises_bp, url_prefix="/exercises")
    app.register_blueprint(workout_exercises_bp)

    @app.route("/")
    def index():
        return jsonify({"message": "Welcome to the Workout Application API!"})
    
    @app.errorhandler(ValueError)
    def handle_value_error(error):
        """Return model-validation errors as JSON responses."""
        db.session.rollback()
        return jsonify({"error": str(error)}), 400
    
    @app.errorhandler(integrityError)
    def handle_integrity_error(error):
        """Roll back failed database writes, such as duplicate names."""
        db.session.rollback()
        return jsonify({"error": "Request conflicts with existing data"}), 409

    @app.errorhandler(ValidationError)
    def handle_schema_validation_error(error):
        """Return Marshmallow field errors in a consistent format."""
        return jsonify({"errors": error.messages}), 400

    return app

if __name__ == "__main__":
    # Start Flask's development server when this file is run directly.
    app = create_app()
    app.run(port=5555, debug=True)
