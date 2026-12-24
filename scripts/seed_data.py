import random
from app import create_app
from app.extensions import db
from app.models.product import Product
from app.models.warehouse import Warehouse
from app.models.category import Category
from app.services.auth_service import AuthService


def main():
    app = create_app("development")
    with app.app_context():
        db.create_all()
        AuthService().ensure_default_admin()
        cat = Category(name="General", slug="general")
        db.session.add(cat)
        db.session.flush()
        for i in range(50):
            db.session.add(Product(sku="SKU-%04d" % i, name="Item %d" % i,
                                   unit_price=random.uniform(1, 200),
                                   reorder_level=random.randint(5, 30), category_id=cat.id))
        db.session.add(Warehouse(code="WH-1", name="Main", city="Pune", capacity=10000))
        db.session.commit()


if __name__ == "__main__":
    main()
