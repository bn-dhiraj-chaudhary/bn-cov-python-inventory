from flask import Blueprint, request, jsonify
from app.services.report_service import ReportService
from app.services.inventory_service import InventoryService
from app.utils.auth import login_required

bp = Blueprint("reports", __name__, url_prefix="/reports")
reports = ReportService()
inventory = InventoryService()


@bp.route("/valuation")
@login_required
def valuation():
    return jsonify(reports.inventory_valuation())


@bp.route("/low-stock")
@login_required
def low_stock():
    return jsonify(inventory.low_stock())


@bp.route("/utilisation")
@login_required
def utilisation():
    return jsonify(inventory.warehouse_utilisation())


@bp.route("/adhoc")
@login_required
def adhoc():
    rows = reports.adhoc_query(request.args["table"], request.args["column"], request.args["value"])
    return jsonify(rows)


@bp.route("/pdf")
@login_required
def pdf():
    return jsonify({"file": reports.render_pdf(request.args.get("name", "valuation"))})


@bp.route("/summary")
def summary():
    return reports.summary_html(request.args.get("title", "Inventory Summary"))
