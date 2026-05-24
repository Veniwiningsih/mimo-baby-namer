"""
MIMO Baby Namer — Flask Web Application
"""

import os
import asyncio
import logging
from flask import Flask, request, jsonify, render_template
from src.core.engine import BabyNamerEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = BabyNamerEngine()


@app.route("/")
def index():
    return render_template("index.html", title="MIMO Baby Namer", tagline="AI Baby Name Generator")


@app.route("/api/process", methods=["POST"])
def api_process():
    data = request.get_json()
    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400
    result = asyncio.run(engine.process(data))
    return jsonify(result)

    @app.route("/api/names", methods=["POST"])
    def api_names():
        """Generate names"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/cultures", methods=["GET"])
    def api_cultures():
        """Available cultures"""
        return jsonify({"status": "ok", "history": engine.get_history()})

    @app.route("/api/check", methods=["POST"])
    def api_check():
        """Check name meaning"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)


@app.route("/api/health")
def api_health():
    return jsonify({"status": "healthy", "model": "MiMo-V2.5", "name": "MIMO Baby Namer"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    logger.info(f"Starting MIMO Baby Namer on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
