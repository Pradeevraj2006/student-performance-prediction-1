from flask import Flask, render_template, request, redirect, url_for
import csv
from model import predict_performance

app = Flask(__name__)

HISTORY_FILE = "history.csv"


def load_history(limit=10):
    """Read latest prediction history"""
    records = []
    try:
        with open(HISTORY_FILE, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                records.append(row)
    except FileNotFoundError:
        pass
    return records[::-1][:limit]


def save_history(data):
    """Save prediction to CSV"""
    with open(HISTORY_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(data)


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        study_hours = int(request.form["study_hours"])
        attendance = int(request.form["attendance"])
        marks = int(request.form["previous_marks"])
        assignments = int(request.form["assignments"])

        result, confidence, grade, motivation, guidance = predict_performance(
    study_hours, attendance, marks, assignments
)


        save_history([
            study_hours,
            attendance,
            marks,
            assignments,
            result,
            confidence,
            grade
        ])

        prediction = {
    "result": result,
    "confidence": confidence,
    "grade": grade,
    "motivation": motivation,
    "guidance": guidance
}


    history = load_history()

    return render_template(
        "index.html",
        prediction=prediction,
        history=history
    )


@app.route("/reset", methods=["POST"])
def reset_history():
    with open(HISTORY_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "study_hours",
            "attendance",
            "previous_marks",
            "assignments",
            "result",
            "confidence",
            "grade"
        ])
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run("0.0.0.0",port=5000)