from flask import Flask, request, jsonify
import hmac
import os
from .load_json import init_db, timestamp

def create_app():
    app = Flask(__name__)
    app.json.sort_keys = False

    init_db()
    # timestamp()
    print('json files loaded')

    #register blueprints
    from app.blueprints.main import main_bp
    app.register_blueprint(main_bp)

    expected_key = os.environ.get("API_KEY", "")
    print(expected_key)
    # Optional paths that don't require the key (e.g., health check)
    public_paths = {}

    @app.before_request
    def enforce_api_key():
        if request.method == "OPTIONS" or request.path in public_paths:
            return None

        provided_key = request.headers.get("X-API-Key", "")
        print(provided_key)
        if not expected_key or not hmac.compare_digest(provided_key, expected_key):
            return jsonify({"error": "Unauthorized"}), 401

        return None

    return app