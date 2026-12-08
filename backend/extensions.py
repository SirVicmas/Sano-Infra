from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

# Create the SQLAlchemy extension instance.
# It manages database connections and ORM operations.
# The instance is connected to the Flask application
# later inside the application factory.
db = SQLAlchemy()

# Create the Flask-Migrate extension instance.
# It manages database schema migrations using Alembic.
# It is also connected to the Flask application later.
migrate = Migrate()