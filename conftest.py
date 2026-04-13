import os
os.environ["DATABASE_URL"] = "sqlite:///:memory:"   # must be set BEFORE config.py is imported

import pytest
from app import create_app
from extensions import db as _db


@pytest.fixture
def app():
    """Create app with in-memory SQLite for testing."""
    app = create_app()
    app.config["TESTING"] = True
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def init_db(app):
    """Provide a clean database for each test."""
    with app.app_context():
        _db.create_all()
        yield _db
        _db.session.remove()
        _db.drop_all()
