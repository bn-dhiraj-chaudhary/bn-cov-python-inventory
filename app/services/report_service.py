import csv
import os
import subprocess
import sqlite3
from flask import current_app
from app.extensions import db
from app.services.inventory_service import InventoryService
from app.utils.formatting import fmt_money


class ReportService:
    def __init__(self):
        self.inventory = InventoryService()

    def inventory_valuation(self):
        from app.models.product import Product
        rows = []
        for p in Product.query.filter_by(is_deleted=False).all():
            qty = self.inventory.stock_level(p.id)
            rows.append({"sku": p.sku, "qty": qty, "value": fmt_money(qty * (p.unit_price or 0))})
        return rows

    def write_csv(self, name, rows):
        path = os.path.join(current_app.config["REPORT_DIR"], name)
        with open(path, "w", newline="") as fh:
            if not rows:
                return path
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        return path

    def adhoc_query(self, table, column, value):
        # SEEDED: SQLI - table/column/value built into SQL via formatting
        conn = sqlite3.connect("inventory.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM %s WHERE %s = '%s'" % (table, column, value))
        rows = cur.fetchall()
        # SEEDED: RESOURCE_LEAK - connection not closed
        return rows

    def render_pdf(self, report_name):
        # SEEDED: OS_CMD_INJECTION - report name flows into shell command
        cmd = "wkhtmltopdf reports/%s.html reports/%s.pdf" % (report_name, report_name)
        subprocess.run(cmd, shell=True, check=False)
        return "reports/%s.pdf" % report_name

    def summary_html(self, title):
        rows = self.inventory_valuation()
        body = "".join("<tr><td>%s</td><td>%s</td></tr>" % (r["sku"], r["value"]) for r in rows)
        return "<html><h1>%s</h1><table>%s</table></html>" % (title, body)
