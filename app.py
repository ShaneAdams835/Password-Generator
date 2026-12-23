
from flask import Flask, jsonify, render_template, request

from password_generator import generate_password


app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    """Display the password generator application."""
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    """Generate a password using the submitted configuration."""

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request. Expected JSON data."
        }), 400

    try:
        length = data.get("length")
        options = data.get("options")

        password = generate_password(length, options)

        return jsonify({
            "password": password
        }), 200

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)
