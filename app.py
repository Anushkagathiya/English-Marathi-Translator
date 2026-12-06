from flask import Flask, render_template, request, jsonify
from translator import translator

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()

    text = data.get("text", "").strip()

    if not text:
        return jsonify({
            "success": False,
            "message": "Please enter English text."
        }), 400

    try:
        hindi = translator(text)

        return jsonify({
            "success": True,
            "english": text,
            "hindi": hindi
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)