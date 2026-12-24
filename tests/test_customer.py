import pytest
from app import create_app
from app.extensions import db
from app.services.customer_service import CustomerService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_customer(app):
    svc = CustomerService()
    item = svc.create({"name": "name-sample", "email": "email-sample", "address": "address-sample", "tier": "tier-sample"})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = CustomerService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = CustomerService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = CustomerService()
    item = svc.create({"name": "name-sample", "email": "email-sample", "address": "address-sample", "tier": "tier-sample"})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = CustomerService()
    svc.create({"name": "name-sample", "email": "email-sample", "address": "address-sample", "tier": "tier-sample"})
    assert svc.stats()["total"] == 1
