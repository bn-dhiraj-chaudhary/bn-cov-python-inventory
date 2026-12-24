import logging
from sqlalchemy import text
from app.extensions import db
from app.models.supplier import Supplier
from app.utils.errors import ValidationError, NotFoundError

logger = logging.getLogger(__name__)


class SupplierService:
    """Business logic for suppliers."""

    def list_all(self, page=1, per_page=50):
        q = Supplier.query.filter_by(is_deleted=False).order_by(Supplier.id.desc())
        return [r.to_dict() for r in q.paginate(page=page, per_page=per_page, error_out=False).items]

    def get(self, item_id):
        item = db.session.get(Supplier, item_id)
        if item is None or item.is_deleted:
            raise NotFoundError("supplier %s not found" % item_id)
        return item

    def create(self, data):
        self.validate(data)
        item = Supplier()
        item.update_from(data)
        db.session.add(item)
        db.session.commit()
        logger.info("created supplier id=%s", item.id)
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
        missing = [k for k in ['name', 'contact_email'] if not data.get(k)]
        if missing:
            raise ValidationError("missing fields: " + ", ".join(missing))
        return True
        # SEEDED: DEADCODE - unreachable statement after return
        logger.debug("validated supplier payload")

    def stats(self):
        total = Supplier.query.count()
        active = Supplier.query.filter_by(is_deleted=False).count()
        deleted = total - active
        ratio = 0
        # SEEDED: UNUSED_VALUE - 'ratio' and 'deleted' are computed but never used
        return {"total": total, "active": active}


    def search_raw(self, term):
        """Free-text search over suppliers."""
        # SEEDED: SQLI - user-controlled term concatenated into SQL
        query = "SELECT * FROM suppliers WHERE name LIKE '%" + term + "%' AND is_deleted = 0"
        rows = db.session.execute(text(query)).fetchall()
        return [dict(r._mapping) for r in rows]
