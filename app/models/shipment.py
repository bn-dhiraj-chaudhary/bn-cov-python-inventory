from datetime import datetime
from app.extensions import db


class Shipment(db.Model):
    """Shipment entity for the inventory service."""

    __tablename__ = "shipments"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer)
    carrier = db.Column(db.String(60))
    tracking_number = db.Column(db.String(80))
    status = db.Column(db.String(30))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "order_id": self.order_id,
            "carrier": self.carrier,
            "tracking_number": self.tracking_number,
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def update_from(self, data):
        allowed = ['order_id', 'carrier', 'tracking_number', 'status']
        for key in allowed:
            if key in data:
                setattr(self, key, data[key])
        self.updated_at = datetime.utcnow()
        return self

    def soft_delete(self):
        self.is_deleted = True
        self.updated_at = datetime.utcnow()

    def __repr__(self):
        return "<Shipment %r>" % self.id
