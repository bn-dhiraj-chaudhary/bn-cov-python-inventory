from functools import wraps
from flask import request, jsonify, g
from app.models.user import User


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        token = request.headers.get("X-API-Token")
        if not token:
            return jsonify({"error": "missing token"}), 401
        user = User.query.filter_by(api_token=token).first()
        if user is None:
            return jsonify({"error": "invalid token"}), 401
        g.user = user
        return fn(*args, **kwargs)
    return wrapper


def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapper(*args, **kwargs):
        if not g.user.is_admin():
            return jsonify({"error": "forbidden"}), 403
        return fn(*args, **kwargs)
    return wrapper
