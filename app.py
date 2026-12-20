import json
import os
from urllib.parse import urlparse

from flask import Flask, render_template, request

FIELDS = {
    "name": "Student name",
    "reg_no": "Registration number",
    "title": "Assignment title",
    "url": "Submission URL",
}


def is_valid_url(value):
    """A valid submission URL must be http(s) and contain a host with a dot."""
    try:
        parsed = urlparse(value)
    except ValueError:
        return False
    return (
        parsed.scheme in ("http", "https")
        and bool(parsed.netloc)
        and "." in (parsed.hostname or "")
    )


def create_app(data_file=None):
    app = Flask(__name__)
    app.config["DATA_FILE"] = data_file or os.environ.get("DATA_FILE", "submissions.json")

    def load():
        if not os.path.exists(app.config["DATA_FILE"]):
            return []
        with open(app.config["DATA_FILE"], encoding="utf-8") as f:
            return json.load(f)

    def save(items):
        with open(app.config["DATA_FILE"], "w", encoding="utf-8") as f:
            json.dump(items, f, indent=2)

    @app.route("/", methods=["GET", "POST"])
    def index():
        errors, message = [], None
        if request.method == "POST":
            data = {k: request.form.get(k, "").strip() for k in FIELDS}
            errors = [f"{label} is required." for k, label in FIELDS.items() if not data[k]]
            if data["url"] and not is_valid_url(data["url"]):
                errors.append("Submission URL is invalid.")
            if not errors:
                items = load()
                items.append(data)
                save(items)
                message = "Submission saved successfully."
            return render_template("index.html", errors=errors, message=message,
                                   submissions=load()), (400 if errors else 200)
        return render_template("index.html", errors=errors, message=message, submissions=load())

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
