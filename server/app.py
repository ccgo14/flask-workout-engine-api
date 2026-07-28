from flask import Flask, make_response, jsonify
from flask_migrate import Migrate
from sqlalchemy.exc import IntegrityError
from marshmallow import ValidationError

from models import db

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True

migrate = Migrate(app, db)
db.init_app(app)


@app.errorhandler(ValueError)
def handle_value_error(error):
    return make_response(jsonify({"error": str(error)}), 400)


@app.errorhandler(IntegrityError)
def handle_integrity_error(error):
    return make_response(jsonify({"error": "Database integrity error: " + str(error.orig)}), 422)


@app.errorhandler(ValidationError)
def handle_validation_error(error):
    return make_response(jsonify({"errors": error.messages}), 400)


@app.route('/')
def index():
    return make_response(jsonify({"message": "Workout API is running"}), 200)


if __name__ == '__main__':
    app.run(port=5555, debug=True)
