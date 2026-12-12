import os
from datetime import timedelta

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
# from app.extensions import db, migrate
# from app.config import Config

def create_app():
    app = Flask(__name__)
    session_secret = os.environ.get("SESSION_SECRET")
    if os.environ.get("RAILWAY_ENVIRONMENT") and not session_secret:
        raise RuntimeError("SESSION_SECRET must be configured on Railway.")
    app.secret_key = session_secret or os.urandom(32)
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get(
            "SESSION_COOKIE_SECURE",
            "true" if os.environ.get("RAILWAY_ENVIRONMENT") else "false",
        ).lower() == "true",
        PERMANENT_SESSION_LIFETIME=timedelta(hours=8),
    )

    # Initialize Flask extensions
    # db.init_app(app)
    # migrate.init_app(app, db)

    # Register Blueprints
    from app.blueprints.auth import auth_bp
    app.register_blueprint(auth_bp)

    from app.blueprints.main import main_bp
    app.register_blueprint(main_bp)

    from app.blueprints.search import search_bp
    app.register_blueprint(search_bp)

    @app.before_request
    def require_login():
        if request.endpoint in {"auth.login", "static"}:
            return None

        if session.get("authenticated"):
            return None

        if request.is_json or request.blueprint == "search":
            return jsonify({"error": "Authentication required"}), 401

        return redirect(url_for("auth.login"))

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        return render_template('errors/500.html'), 500

    return app