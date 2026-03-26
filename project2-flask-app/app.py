from flask import Flask, render_template, request
import json
import os

app = Flask(__name__)

HIGHSCORES_FILE = "highscores.json"


def get_highscores():
    if not os.path.exists(HIGHSCORES_FILE):
        return []

    try:
        with open(HIGHSCORES_FILE, "r") as f:
            data = json.load(f)
            if isinstance(data, list):
                return sorted(data, reverse=True)[:5]
            return []
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_highscore(score):
    highscores = get_highscores()
    highscores.append(score)
    highscores = sorted(highscores, reverse=True)[:5]

    with open(HIGHSCORES_FILE, "w") as f:
        json.dump(highscores, f)


@app.route("/", methods=["GET", "POST"])
def index():
    message = ""

    if request.method == "POST":
        try:
            score = int(request.form.get("score", "").strip())
            save_highscore(score)
            message = f"Score {score} saved!"
        except ValueError:
            message = "Please enter a valid number."

    highscores = get_highscores()
    return render_template("index.html", highscores=highscores, message=message)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
