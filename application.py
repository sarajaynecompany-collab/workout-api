from flask import Flask, jsonify

application = Flask(__name__)

workouts = [
    {"id": 1, "name": "Upper Body Strength", "duration": 45},
    {"id": 2, "name": "Lower Body Strength", "duration": 50},
    {"id": 3, "name": "Conditioning", "duration": 30}
]

@application.route("/")
def home():
    return "Workout API is running!"

@application.route("/workouts")
def get_workouts():
    return jsonify(workouts)

@application.route("/workouts/<int:workout_id>")
def get_workout(workout_id):
    workout = next((w for w in workouts if w["id"] == workout_id), None)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    return jsonify(workout)

if __name__ == "__main__":
    application.run(debug=True)