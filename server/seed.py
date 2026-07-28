import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from datetime import date

from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():
    # Delete existing data in dependency order
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Create exercises
    pushups = Exercise(name="Push-ups", category="Strength", equipment_needed=False)
    squats = Exercise(name="Squats", category="Strength", equipment_needed=False)
    running = Exercise(name="Running", category="Cardio", equipment_needed=False)

    db.session.add_all([pushups, squats, running])
    db.session.commit()

    # Create workouts
    workout1 = Workout(date=date(2026, 7, 28), duration_minutes=45, notes="Morning session")
    workout2 = Workout(date=date(2026, 7, 29), duration_minutes=30, notes="Evening cardio")

    db.session.add_all([workout1, workout2])
    db.session.commit()

    # Create workout-exercise links
    we1 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=pushups.id,
        reps=10,
        sets=3
    )
    we2 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=squats.id,
        reps=15,
        sets=3
    )
    we3 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=running.id,
        duration_seconds=1800
    )

    db.session.add_all([we1, we2, we3])
    db.session.commit()

    print("Seeding completed successfully.")
