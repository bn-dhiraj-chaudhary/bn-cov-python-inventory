import pytest
from app import create_app
from app.extensions import db
from app.services.stock_movement_service import StockMovementService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_stock_movement(app):
    svc = StockMovementService()
    item = svc.create({"product_id": 1, "warehouse_id": 1, "quantity": 1, "reason": "reason-sample"})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = StockMovementService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = StockMovementService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = StockMovementService()
    item = svc.create({"product_id": 1, "warehouse_id": 1, "quantity": 1, "reason": "reason-sample"})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = StockMovementService()
    svc.create({"product_id": 1, "warehouse_id": 1, "quantity": 1, "reason": "reason-sample"})
    assert svc.stats()["total"] == 1
