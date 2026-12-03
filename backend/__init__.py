from dotenv import load_dotenv
from flask import Flask

from backend.config import Config
from backend.extensions import db, migrate


def create_app(test_config=None):
    # Load environment variables from the .env file.
    load_dotenv()

    # Create the Flask application.
    # Tell Flask where to find the HTML templates.
    app = Flask(
        __name__,
        template_folder="../frontend/templates",
    )

    # Load the application settings.
    app.config.from_object(Config)

    # Allow tests to provide their own settings.
    if test_config:
        app.config.update(test_config)

    # Stop the application if no database URL is configured.
    if not app.config.get("SQLALCHEMY_DATABASE_URI"):
        raise RuntimeError(
            "DATABASE_URL is not set. "
            "Add it to your .env file or provide it in the application configuration."
        )

    # Connect SQLAlchemy to this Flask application.
    db.init_app(app)

    # Load the models so Flask-Migrate can detect their tables.
    from backend import models  # noqa: F401

    # Connect Flask-Migrate to the application and SQLAlchemy.
    migrate.init_app(app, db)

    # Import and register the patient routes.
    from backend.routes.patients import patients_bp

    app.register_blueprint(patients_bp)

    return app