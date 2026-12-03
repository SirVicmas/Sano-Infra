import pytest

from backend import create_app
from backend.extensions import db


@pytest.fixture()
def app():
    # Create a test application with a separate in-memory database.
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret",
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    })

    with app.app_context():
        # Create the database tables for the test.
        db.create_all()

        yield app

        # Clean up after the test.
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    # Create a test client to send requests to Flask.
    return app.test_client()
