from marshmallow import Schema, fields, validate, ValidationError


class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    workout_id = fields.Integer()
    exercise_id = fields.Integer()
    reps = fields.Integer(validate=validate.Range(min=0, error="Reps must be non-negative."))
    sets = fields.Integer(validate=validate.Range(min=0, error="Sets must be non-negative."))
    duration_seconds = fields.Integer(validate=validate.Range(min=0, error="Duration must be non-negative."))


class ExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, error="Name must be at least 2 characters."))
    category = fields.String()
    equipment_needed = fields.Boolean()

    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema, exclude=('exercise',)))


class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Integer(validate=validate.Range(min=1, error="Duration must be at least 1 minute."))
    notes = fields.String()

    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema, exclude=('workout',)))
