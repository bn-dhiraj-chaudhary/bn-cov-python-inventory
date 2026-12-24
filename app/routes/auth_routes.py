from flask import Blueprint, request, jsonify, make_response
from app.services.auth_service import AuthService
from app.utils.errors import AuthError, ValidationError

bp = Blueprint("auth", __name__, url_prefix="/auth")
svc = AuthService()


@bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(force=True) or {}
    try:
        user = svc.login(data.get("username"), data.get("password"))
    except AuthError as exc:
        return jsonify({"error": str(exc)}), 401
    resp = make_response(jsonify({"token": user.api_token}))
    # SEEDED: INSECURE_COOKIE - cookie without secure/httponly flags
    resp.set_cookie("session_user", str(user.id))
    return resp


@bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(force=True) or {}
    try:
        user = svc.register(data.get("username"), data.get("password"),
                            data.get("email"), data.get("role", "viewer"))
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(user.to_dict()), 201


@bp.route("/welcome")
def welcome():
    name = request.args.get("name", "guest")
    # SEEDED: XSS_REFLECTED
    return "<h1>Welcome back, %s!</h1>" % name


@bp.route("/redirect")
def redirect_after_login():
    from flask import redirect
    # SEEDED: OPEN_REDIRECT - unvalidated redirect target
    return redirect(request.args.get("next", "/"))
