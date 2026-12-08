
import os

import pytest

from backend import create_app
from backend.extensions import db


@pytest.fixture()
def app():
    # Read the dedicated PostgreSQL test database URL.
    # This keeps automated tests separate from the production database.
    test_database_url = os.getenv("TEST_DATABASE_URL")

    # Stop the tests if the test database URL is missing.
    # Do not allow tests to run with an unknown database configuration.
    if not test_database_url:
        raise RuntimeError(
            "TEST_DATABASE_URL is not set. "
            "Configure a dedicated PostgreSQL test database."
        )

    # Create a Flask application with settings for automated tests.
    # Override the default database URL with the test database URL.
    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret",
        "SQLALCHEMY_DATABASE_URI": test_database_url,
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    })

    # Enter the Flask application context.
    # SQLAlchemy needs this context to work with the application.
    with app.app_context():

        # Create the database tables required by the tests.
        db.create_all()

        try:
            # Provide the application to the test.
            yield app

        finally:
            # Remove the database session.
            db.session.remove()

            # Drop the test tables after the test completes.
            db.drop_all()


@pytest.fixture()
def client(app):
    # Create a Flask test client.
    # Tests can send HTTP requests without starting a web server.
    return app.test_client()
