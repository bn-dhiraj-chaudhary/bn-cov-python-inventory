from datetime import datetime
from app.extensions import db


class Product(db.Model):
    """Product entity for the inventory service."""

    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    sku = db.Column(db.String(64))
    name = db.Column(db.String(200))
    description = db.Column(db.Text)
    unit_price = db.Column(db.Float)
    reorder_level = db.Column(db.Integer)
    category_id = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "sku": self.sku,
            "name": self.name,
            "description": self.description,
            "unit_price": self.unit_price,
            "reorder_level": self.reorder_level,
            "category_id": self.category_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def update_from(self, data):
        allowed = ['sku', 'name', 'description', 'unit_price', 'reorder_level', 'category_id']
        for key in allowed:
            if key in data:
                setattr(self, key, data[key])
        self.updated_at = datetime.utcnow()
        return self

    def soft_delete(self):
        self.is_deleted = True
        self.updated_at = datetime.utcnow()

    def __repr__(self):
        return "<Product %r>" % self.id
