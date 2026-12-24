from flask import Blueprint, request, jsonify
from app.utils.auth import admin_required
from app.utils import shell, serialization, files

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/backup", methods=["POST"])
@admin_required
def backup():
    data = request.get_json(force=True) or {}
    rc = shell.run_backup(data.get("db", "inventory"), data.get("dest", "/var/backups"))
    return jsonify({"rc": rc})


@bp.route("/ping")
@admin_required
def ping():
    return jsonify({"rc": shell.ping_host(request.args.get("host", "localhost"))})


@bp.route("/calc")
@admin_required
def calc():
    return jsonify({"result": serialization.calc_expression(request.args.get("expr", "0"))})


@bp.route("/hook", methods=["POST"])
@admin_required
def hook():
    return jsonify({"result": serialization.run_hook(request.get_data(as_text=True))})


@bp.route("/upload", methods=["POST"])
@admin_required
def upload():
    path = files.save_upload(request.files["file"])
    return jsonify({"saved": path})


@bp.route("/logs")
@admin_required
def logs():
    return files.read_report(request.args.get("name", "app.log"))
