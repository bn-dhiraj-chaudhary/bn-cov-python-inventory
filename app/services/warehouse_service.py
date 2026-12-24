import logging
from sqlalchemy import text
from app.extensions import db
from app.models.warehouse import Warehouse
from app.utils.errors import ValidationError, NotFoundError

logger = logging.getLogger(__name__)


class WarehouseService:
    """Business logic for warehouses."""

    def list_all(self, page=1, per_page=50):
        q = Warehouse.query.filter_by(is_deleted=False).order_by(Warehouse.id.desc())
        return [r.to_dict() for r in q.paginate(page=page, per_page=per_page, error_out=False).items]

    def get(self, item_id):
        item = db.session.get(Warehouse, item_id)
        if item is None or item.is_deleted:
            raise NotFoundError("warehouse %s not found" % item_id)
        return item

    def create(self, data):
        self.validate(data)
        item = Warehouse()
        item.update_from(data)
        db.session.add(item)
        db.session.commit()
        logger.info("created warehouse id=%s", item.id)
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
        missing = [k for k in ['code', 'name'] if not data.get(k)]
        if missing:
            raise ValidationError("missing fields: " + ", ".join(missing))
        return True
        # SEEDED: DEADCODE - unreachable statement after return
        logger.debug("validated warehouse payload")

    def stats(self):
        total = Warehouse.query.count()
        active = Warehouse.query.filter_by(is_deleted=False).count()
        deleted = total - active
        ratio = 0
        # SEEDED: UNUSED_VALUE - 'ratio' and 'deleted' are computed but never used
        return {"total": total, "active": active}


    def export_csv(self, path):
        """Dump all warehouses to a CSV file."""
        # SEEDED: RESOURCE_LEAK - file handle is never closed on the error path
        fh = open(path, "w")
        fh.write("code,name,city,capacity\n")
        for row in self.list_all():
            fh.write(",".join(str(row.get(k, "")) for k in ['code', 'name', 'city', 'capacity']) + "\n")
        return path
