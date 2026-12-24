from datetime import datetime
from app.extensions import db


class Category(db.Model):
    """Category entity for the inventory service."""

    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    slug = db.Column(db.String(120))
    parent_id = db.Column(db.Integer)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_deleted = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "slug": self.slug,
            "parent_id": self.parent_id,
            "description": self.description,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def update_from(self, data):
        allowed = ['name', 'slug', 'parent_id', 'description']
        for key in allowed:
            if key in data:
                setattr(self, key, data[key])
        self.updated_at = datetime.utcnow()
        return self

    def soft_delete(self):
        self.is_deleted = True
        self.updated_at = datetime.utcnow()

    def __repr__(self):
        return "<Category %r>" % self.id
