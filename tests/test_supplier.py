import pytest
from app import create_app
from app.extensions import db
from app.services.supplier_service import SupplierService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_supplier(app):
    svc = SupplierService()
    item = svc.create({"name": "name-sample", "contact_email": "contact_email-sample", "phone": "phone-sample", "rating": 1.5})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = SupplierService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = SupplierService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = SupplierService()
    item = svc.create({"name": "name-sample", "contact_email": "contact_email-sample", "phone": "phone-sample", "rating": 1.5})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = SupplierService()
    svc.create({"name": "name-sample", "contact_email": "contact_email-sample", "phone": "phone-sample", "rating": 1.5})
    assert svc.stats()["total"] == 1
