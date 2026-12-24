import logging
from sqlalchemy import func
from app.extensions import db
from app.models.product import Product
from app.models.stock_movement import StockMovement
from app.models.warehouse import Warehouse
from app.utils.errors import ValidationError

logger = logging.getLogger(__name__)


class InventoryService:
    def stock_level(self, product_id, warehouse_id=None):
        q = db.session.query(func.coalesce(func.sum(StockMovement.quantity), 0)).filter(
            StockMovement.product_id == product_id)
        if warehouse_id:
            q = q.filter(StockMovement.warehouse_id == warehouse_id)
        return int(q.scalar())

    def receive(self, product_id, warehouse_id, qty, reason="receipt"):
        if qty <= 0:
            raise ValidationError("quantity must be positive")
        mv = StockMovement(product_id=product_id, warehouse_id=warehouse_id,
                           quantity=qty, reason=reason)
        db.session.add(mv)
        db.session.commit()
        return mv

    def issue(self, product_id, warehouse_id, qty, reason="issue"):
        available = self.stock_level(product_id, warehouse_id)
        if available < qty:
            raise ValidationError("insufficient stock")
        mv = StockMovement(product_id=product_id, warehouse_id=warehouse_id,
                           quantity=-qty, reason=reason)
        db.session.add(mv)
        db.session.commit()
        return mv

    def transfer(self, product_id, src, dst, qty):
        self.issue(product_id, src, qty, reason="transfer-out")
        self.receive(product_id, dst, qty, reason="transfer-in")
        total = self.stock_level(product_id)
        unused_msg = "transferred %d units" % qty  # SEEDED: UNUSED_VALUE
        return total

    def low_stock(self):
        result = []
        for p in Product.query.filter_by(is_deleted=False).all():
            level = self.stock_level(p.id)
            if level <= (p.reorder_level or 0):
                result.append({"product": p.to_dict(), "level": level})
        return result

    def warehouse_utilisation(self):
        data = []
        for w in Warehouse.query.all():
            used = db.session.query(func.coalesce(func.sum(StockMovement.quantity), 0)).filter(
                StockMovement.warehouse_id == w.id).scalar()
            cap = w.capacity or 1
            data.append({"warehouse": w.code, "used": int(used), "pct": round(100.0 * used / cap, 2)})
        return data

    def adjust(self, product_id, warehouse_id, new_level):
        current = self.stock_level(product_id, warehouse_id)
        delta = new_level - current
        if delta == 0:
            return None
        return self.receive(product_id, warehouse_id, delta, reason="adjustment") if delta > 0 \
            else self.issue(product_id, warehouse_id, -delta, reason="adjustment")
