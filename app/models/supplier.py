from datetime import datetime
from app.extensions import db


class Supplier(db.Model):
    """Supplier entity for the inventory service."""

    __tablename__ = "suppliers"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))
    contact_email = db.Column(db.String(200))
    phone = db.Column(db.String(40))
    rating = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "contact_email": self.contact_email,
            "phone": self.phone,
            "rating": self.rating,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def update_from(self, data):
        allowed = ['name', 'contact_email', 'phone', 'rating']
        for key in allowed:
            if key in data:
                setattr(self, key, data[key])
        self.updated_at = datetime.utcnow()
        return self

    def soft_delete(self):
        self.is_deleted = True
        self.updated_at = datetime.utcnow()

    def __repr__(self):
        return "<Supplier %r>" % self.id
