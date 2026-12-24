from flask import Blueprint, request, jsonify
from app.services.integration_service import IntegrationService
from app.utils.auth import login_required

bp = Blueprint("integration", __name__, url_prefix="/integration")
svc = IntegrationService()


@bp.route("/erp/sync", methods=["POST"])
@login_required
def erp_sync():
    data = request.get_json(force=True) or {}
    return jsonify(svc.sync_erp(data["endpoint"], data.get("payload", {})))


@bp.route("/catalog/import", methods=["POST"])
@login_required
def catalog_import():
    return jsonify(svc.import_remote_catalog(request.get_json(force=True)["url"]))


@bp.route("/snapshot/import", methods=["POST"])
@login_required
def snapshot_import():
    return jsonify(svc.import_snapshot(request.get_data()))


@bp.route("/health")
def health():
    return jsonify({"status": "ok"})
