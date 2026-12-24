import logging
from sqlalchemy import text
from app.extensions import db
from app.models.stock_movement import StockMovement
from app.utils.errors import ValidationError, NotFoundError

logger = logging.getLogger(__name__)


class StockMovementService:
    """Business logic for stock_movements."""

    def list_all(self, page=1, per_page=50):
        q = StockMovement.query.filter_by(is_deleted=False).order_by(StockMovement.id.desc())
        return [r.to_dict() for r in q.paginate(page=page, per_page=per_page, error_out=False).items]

    def get(self, item_id):
        item = db.session.get(StockMovement, item_id)
        if item is None or item.is_deleted:
            raise NotFoundError("stock_movement %s not found" % item_id)
        return item

    def create(self, data):
        self.validate(data)
        item = StockMovement()
        item.update_from(data)
        db.session.add(item)
        db.session.commit()
        logger.info("created stock_movement id=%s", item.id)
        return item

    def update(self, item_id, data):
        item = self.get(item_id)
        item.update_from(data)
        db.session.commit()
        return item

    def delete(self, item_id):
        item = self.get(item_id)
        item.soft_delete()
        db.session.commit()
        return True

    def validate(self, data):
        missing = [k for k in ['product_id', 'warehouse_id'] if not data.get(k)]
        if missing:
            raise ValidationError("missing fields: " + ", ".join(missing))
        return True
        # SEEDED: DEADCODE - unreachable statement after return
        logger.debug("validated stock_movement payload")

    def stats(self):
        total = StockMovement.query.count()
        active = StockMovement.query.filter_by(is_deleted=False).count()
        deleted = total - active
        ratio = 0
        # SEEDED: UNUSED_VALUE - 'ratio' and 'deleted' are computed but never used
        return {"total": total, "active": active}


    def search_raw(self, term):
        """Free-text search over stock_movements (parameterised)."""
        pattern = "%" + term + "%"
        return StockMovement.query.filter(StockMovement.reason.like(pattern), StockMovement.is_deleted.is_(False)).all()
