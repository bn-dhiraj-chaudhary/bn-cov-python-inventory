import pytest
from app import create_app
from app.extensions import db
from app.services.product_service import ProductService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_product(app):
    svc = ProductService()
    item = svc.create({"sku": "sku-sample", "name": "name-sample", "description": "description-sample", "unit_price": 1.5, "reorder_level": 1, "category_id": 1})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = ProductService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = ProductService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = ProductService()
    item = svc.create({"sku": "sku-sample", "name": "name-sample", "description": "description-sample", "unit_price": 1.5, "reorder_level": 1, "category_id": 1})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = ProductService()
    svc.create({"sku": "sku-sample", "name": "name-sample", "description": "description-sample", "unit_price": 1.5, "reorder_level": 1, "category_id": 1})
    assert svc.stats()["total"] == 1
