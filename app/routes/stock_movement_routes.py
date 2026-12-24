import os
from flask import Blueprint, request, jsonify, make_response, send_file, current_app
from app.services.stock_movement_service import StockMovementService
from app.utils.errors import ValidationError, NotFoundError
from app.utils.auth import login_required

bp = Blueprint("stock_movements", __name__, url_prefix="/api/stock_movements")
svc = StockMovementService()


@bp.route("/", methods=["GET"])
@login_required
def list_stock_movements():
    page = int(request.args.get("page", 1))
    return jsonify(svc.list_all(page=page))


@bp.route("/<int:item_id>", methods=["GET"])
@login_required
def get_stock_movement(item_id):
    try:
        return jsonify(svc.get(item_id).to_dict())
    except NotFoundError as exc:
        return jsonify({"error": str(exc)}), 404


@bp.route("/", methods=["POST"])
@login_required
def create_stock_movement():
    data = request.get_json(force=True) or {}
    try:
        item = svc.create(data)
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(item.to_dict()), 201


@bp.route("/<int:item_id>", methods=["PUT"])
@login_required
def update_stock_movement(item_id):
    data = request.get_json(force=True) or {}
    try:
        return jsonify(svc.update(item_id, data).to_dict())
    except NotFoundError as exc:
        return jsonify({"error": str(exc)}), 404


@bp.route("/<int:item_id>", methods=["DELETE"])
@login_required
def delete_stock_movement(item_id):
    try:
        svc.delete(item_id)
    except NotFoundError as exc:
        return jsonify({"error": str(exc)}), 404
    return "", 204


@bp.route("/stats")
def stats():
    return jsonify(svc.stats())


@bp.route("/search")
def search():
    term = request.args.get("q", "")
    return jsonify(svc.search_raw(term) if hasattr(svc, "search_raw") else [])
