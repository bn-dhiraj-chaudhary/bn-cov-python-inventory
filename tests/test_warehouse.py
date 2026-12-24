import pytest
from app import create_app
from app.extensions import db
from app.services.warehouse_service import WarehouseService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_warehouse(app):
    svc = WarehouseService()
    item = svc.create({"code": "code-sample", "name": "name-sample", "city": "city-sample", "capacity": 1})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = WarehouseService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = WarehouseService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = WarehouseService()
    item = svc.create({"code": "code-sample", "name": "name-sample", "city": "city-sample", "capacity": 1})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = WarehouseService()
    svc.create({"code": "code-sample", "name": "name-sample", "city": "city-sample", "capacity": 1})
    assert svc.stats()["total"] == 1
