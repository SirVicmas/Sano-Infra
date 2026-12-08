import os


class Config:
    # Read the Flask secret key from an environment variable.
    # This avoids storing sensitive values directly in the source code.
    SECRET_KEY = os.getenv("SECRET_KEY")

    # Read the database connection URL from the environment.
    # This allows the application to use different databases
    # in development, testing and production.
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")

    # Disable SQLAlchemy's modification tracking system.
    # This reduces unnecessary resource usage because the feature
    # is not required by this application.
    SQLALCHEMY_TRACK_MODIFICATIONS = False