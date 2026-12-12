import hmac
import os
import secrets

from flask import abort, redirect, render_template, request, session, url_for

from app.blueprints.auth import auth_bp


def _csrf_token():
    token = session.get("_csrf_token")
    if token is None:
        token = secrets.token_urlsafe(32)
        session["_csrf_token"] = token
    return token


def _validate_csrf_token():
    expected = session.get("_csrf_token", "")
    provided = request.form.get("csrf_token", "")
    if not expected or not provided or not hmac.compare_digest(provided, expected):
        abort(400)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    status_code = 200

    if request.method == "POST":
        _validate_csrf_token()
        expected_key = os.environ.get("ACCESS_KEY", "")
        provided_key = request.form.get("access_key", "")

        if not expected_key:
            error = "Access is not configured. Please contact the site administrator."
            status_code = 503
        elif hmac.compare_digest(provided_key, expected_key):
            session.clear()
            session["authenticated"] = True
            session["_csrf_token"] = secrets.token_urlsafe(32)
            session.permanent = True
            return redirect(url_for("main.index"))
        else:
            error = "Invalid access key."
            status_code = 401

    return (
        render_template("auth/login.html", csrf_token=_csrf_token(), error=error),
        status_code,
    )


@auth_bp.route("/logout", methods=["POST"])
def logout():
    _validate_csrf_token()
    session.clear()
    return redirect(url_for("auth.login"))
