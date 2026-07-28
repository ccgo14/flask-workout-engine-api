from flask import Flask, make_response, jsonify, request
from flask_migrate import Migrate
from sqlalchemy.exc import IntegrityError
from marshmallow import ValidationError

from models import db, Exercise, Workout, WorkoutExercise
from schemas import ExerciseSchema, WorkoutSchema, WorkoutExerciseSchema

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True

migrate = Migrate(app, db)
db.init_app(app)


# ---------------------------------------------------------------------------
# Global Error Handlers
# ---------------------------------------------------------------------------

@app.errorhandler(ValueError)
def handle_value_error(error):
    return make_response(jsonify({"error": str(error)}), 400)


@app.errorhandler(IntegrityError)
def handle_integrity_error(error):
    return make_response(jsonify({"error": "Database integrity error: " + str(error.orig)}), 422)


@app.errorhandler(ValidationError)
def handle_validation_error(error):
    return make_response(jsonify({"errors": error.messages}), 400)


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    return make_response(jsonify({"message": "Workout API is running"}), 200)


@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    return make_response(jsonify(WorkoutSchema(many=True).dump(workouts)), 200)


@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = db.session.get(Workout, id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)
    return make_response(jsonify(WorkoutSchema().dump(workout)), 200)


@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()
    workout = WorkoutSchema().load(data)
    new_workout = Workout(**workout)
    db.session.add(new_workout)
    db.session.commit()
    return make_response(jsonify(WorkoutSchema().dump(new_workout)), 201)


@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = db.session.get(Workout, id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)
    db.session.delete(workout)
    db.session.commit()
    return make_response("", 204)


@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    return make_response(jsonify(ExerciseSchema(many=True).dump(exercises)), 200)


@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)
    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)
    return make_response(jsonify(ExerciseSchema().dump(exercise)), 200)


@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()
    exercise = ExerciseSchema().load(data)
    new_exercise = Exercise(**exercise)
    db.session.add(new_exercise)
    db.session.commit()
    return make_response(jsonify(ExerciseSchema().dump(new_exercise)), 201)


@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)
    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)
    db.session.delete(exercise)
    db.session.commit()
    return make_response("", 204)


@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)
    if not workout or not exercise:
        return make_response(jsonify({"error": "Workout or Exercise not found"}), 404)
    data = request.get_json()
    workout_exercise = WorkoutExercise(
        workout_id=workout_id,
        exercise_id=exercise_id,
        reps=data.get('reps'),
        sets=data.get('sets'),
        duration_seconds=data.get('duration_seconds')
    )
    db.session.add(workout_exercise)
    db.session.commit()
    return make_response(jsonify(WorkoutExerciseSchema().dump(workout_exercise)), 201)


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    app.run(port=5555, debug=True)
