from datetime import datetime
from app.extensions import db


class Customer(db.Model):
    """Customer entity for the inventory service."""

    __tablename__ = "customers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))
    email = db.Column(db.String(200))
    address = db.Column(db.Text)
    tier = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "address": self.address,
            "tier": self.tier,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def update_from(self, data):
        allowed = ['name', 'email', 'address', 'tier']
        for key in allowed:
            if key in data:
                setattr(self, key, data[key])
        self.updated_at = datetime.utcnow()
        return self

    def soft_delete(self):
        self.is_deleted = True
        self.updated_at = datetime.utcnow()

    def __repr__(self):
        return "<Customer %r>" % self.id
