# Use Python 3.12 on a small Debian image.
FROM python:3.12-slim

# Set the working directory inside the image.
WORKDIR /app

# Prevent Python from creating bytecode files.
ENV PYTHONDONTWRITEBYTECODE=1

# Send Python output directly to the container logs.
ENV PYTHONUNBUFFERED=1

# Copy the dependency lock file into the image.
COPY requirements.txt .

# Install the exact dependencies and verify their hashes.
RUN pip install --no-cache-dir --require-hashes -r requirements.txt

# Copy the Flask application code.
COPY backend/ ./backend/

# Copy the HTML templates and static files.
COPY frontend/ ./frontend/

# Copy the database migration files.
COPY migrations/ ./migrations/

# Create a system group and an unprivileged application user.
RUN addgroup --system app \
    && adduser --system --ingroup app --no-create-home app

# Run the application as the unprivileged user.
USER app

# Run Gunicorn and listen on port 8000.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "backend:create_app()"]
