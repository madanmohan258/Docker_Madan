from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Flask Backend is running"
    })

@app.route("/process", methods=["POST"])
def process():
    data = request.get_json() or {}
    name = data.get("name")

    if not name:
        return jsonify({
            "error": "Name is required"
        }), 400

    return jsonify({
        "message": f"Hello {name}! Data received successfully."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
