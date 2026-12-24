import pytest
from app import create_app
from app.extensions import db
from app.services.inventory_service import InventoryService
from app.utils.errors import ValidationError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app


def test_receive_and_level(app):
    svc = InventoryService()
    svc.receive(1, 1, 10)
    assert svc.stock_level(1, 1) == 10


def test_issue_insufficient(app):
    with pytest.raises(ValidationError):
        InventoryService().issue(1, 1, 5)


def test_transfer(app):
    svc = InventoryService()
    svc.receive(1, 1, 10)
    svc.transfer(1, 1, 2, 4)
    assert svc.stock_level(1, 2) == 4
