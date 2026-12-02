from flask import Flask, jsonify, send_from_directory
from pathlib import Path

from backend.routes.api import api

ROOT = Path(__file__).resolve().parent.parent
app = Flask(__name__, static_folder=str(ROOT / "frontend"), static_url_path="")
app.register_blueprint(api, url_prefix="/api")


@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.errorhandler(404)
def not_found(_error):
    return jsonify({"error": "Recurso não encontrado."}), 404


if __name__ == "__main__":
    app.run(debug=True)
