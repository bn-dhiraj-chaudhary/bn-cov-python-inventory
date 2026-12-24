from datetime import datetime
from app.extensions import db


class Warehouse(db.Model):
    """Warehouse entity for the inventory service."""

    __tablename__ = "warehouses"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(32))
    name = db.Column(db.String(150))
    city = db.Column(db.String(100))
    capacity = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "code": self.code,
            "name": self.name,
            "city": self.city,
            "capacity": self.capacity,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def update_from(self, data):
        allowed = ['code', 'name', 'city', 'capacity']
        for key in allowed:
            if key in data:
                setattr(self, key, data[key])
        self.updated_at = datetime.utcnow()
        return self

    def soft_delete(self):
        self.is_deleted = True
        self.updated_at = datetime.utcnow()

    def __repr__(self):
        return "<Warehouse %r>" % self.id
