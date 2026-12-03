from dotenv import load_dotenv
from flask import Flask

from backend.config import Config
from backend.extensions import db, migrate


def create_app(test_config=None):
    load_dotenv()

    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    if not app.config.get("SQLALCHEMY_DATABASE_URI"):
        raise RuntimeError(
            "DATABASE_URL is not set. "
            "Add it to your .env file or provide it in the application configuration."
        )

    db.init_app(app)
    from backend import models
    migrate.init_app(app, db)

    return app
