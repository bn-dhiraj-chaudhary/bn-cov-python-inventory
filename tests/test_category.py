import pytest
from app import create_app
from app.extensions import db
from app.services.category_service import CategoryService
from app.utils.errors import ValidationError, NotFoundError


@pytest.fixture
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


def test_create_category(app):
    svc = CategoryService()
    item = svc.create({"name": "name-sample", "slug": "slug-sample", "parent_id": 1, "description": "description-sample"})
    assert item.id is not None


def test_validate_rejects_empty(app):
    svc = CategoryService()
    with pytest.raises(ValidationError):
        svc.create({})


def test_get_missing(app):
    svc = CategoryService()
    with pytest.raises(NotFoundError):
        svc.get(9999)


def test_delete_soft(app):
    svc = CategoryService()
    item = svc.create({"name": "name-sample", "slug": "slug-sample", "parent_id": 1, "description": "description-sample"})
    svc.delete(item.id)
    with pytest.raises(NotFoundError):
        svc.get(item.id)


def test_stats(app):
    svc = CategoryService()
    svc.create({"name": "name-sample", "slug": "slug-sample", "parent_id": 1, "description": "description-sample"})
    assert svc.stats()["total"] == 1
