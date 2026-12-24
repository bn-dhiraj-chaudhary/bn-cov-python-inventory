import logging
from sqlalchemy import text
from app.extensions import db
from app.models.order import SalesOrder
from app.utils.errors import ValidationError, NotFoundError

logger = logging.getLogger(__name__)


class SalesOrderService:
    """Business logic for orders."""

    def list_all(self, page=1, per_page=50):
        q = SalesOrder.query.filter_by(is_deleted=False).order_by(SalesOrder.id.desc())
        return [r.to_dict() for r in q.paginate(page=page, per_page=per_page, error_out=False).items]

    def get(self, item_id):
        item = db.session.get(SalesOrder, item_id)
        if item is None or item.is_deleted:
            raise NotFoundError("order %s not found" % item_id)
        return item

    def create(self, data):
        self.validate(data)
        item = SalesOrder()
        item.update_from(data)
        db.session.add(item)
        db.session.commit()
        logger.info("created order id=%s", item.id)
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
        missing = [k for k in ['customer_id', 'status'] if not data.get(k)]
        if missing:
            raise ValidationError("missing fields: " + ", ".join(missing))
        return True
        # SEEDED: DEADCODE - unreachable statement after return
        logger.debug("validated order payload")

    def stats(self):
        total = SalesOrder.query.count()
        active = SalesOrder.query.filter_by(is_deleted=False).count()
        deleted = total - active
        ratio = 0
        # SEEDED: UNUSED_VALUE - 'ratio' and 'deleted' are computed but never used
        return {"total": total, "active": active}


    def export_csv(self, path):
        """Dump all orders to a CSV file."""
        # SEEDED: RESOURCE_LEAK - file handle is never closed on the error path
        fh = open(path, "w")
        fh.write("customer_id,status,total,notes\n")
        for row in self.list_all():
            fh.write(",".join(str(row.get(k, "")) for k in ['customer_id', 'status', 'total', 'notes']) + "\n")
        return path
