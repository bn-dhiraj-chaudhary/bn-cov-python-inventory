import pytest
from app import create_app
from app.extensions import db
from app.services.order_service import SalesOrderService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_order(app):
    svc = SalesOrderService()
    item = svc.create({"customer_id": 1, "status": "status-sample", "total": 1.5, "notes": "notes-sample"})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = SalesOrderService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = SalesOrderService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = SalesOrderService()
    item = svc.create({"customer_id": 1, "status": "status-sample", "total": 1.5, "notes": "notes-sample"})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = SalesOrderService()
    svc.create({"customer_id": 1, "status": "status-sample", "total": 1.5, "notes": "notes-sample"})
    assert svc.stats()["total"] == 1
