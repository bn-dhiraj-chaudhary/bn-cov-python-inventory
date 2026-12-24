import pytest
from app import create_app
from app.extensions import db
from app.services.shipment_service import ShipmentService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_shipment(app):
    svc = ShipmentService()
    item = svc.create({"order_id": 1, "carrier": "carrier-sample", "tracking_number": "tracking_number-sample", "status": "status-sample"})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = ShipmentService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = ShipmentService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = ShipmentService()
    item = svc.create({"order_id": 1, "carrier": "carrier-sample", "tracking_number": "tracking_number-sample", "status": "status-sample"})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = ShipmentService()
    svc.create({"order_id": 1, "carrier": "carrier-sample", "tracking_number": "tracking_number-sample", "status": "status-sample"})
    assert svc.stats()["total"] == 1
