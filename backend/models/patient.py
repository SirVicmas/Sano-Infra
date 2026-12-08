# Import datetime utilities to create timezone-aware timestamps.
from datetime import datetime, timezone

from backend.extensions import db


# Define the Patient database model.
# SQLAlchemy maps this Python class to the patients database table.
class Patient(db.Model):
    # Set the database table name explicitly.
    __tablename__ = "patients"

    # Primary key.
    # Each patient record has a unique integer ID.
    id = db.Column(db.Integer, primary_key=True)

    # Unique identifier assigned to the patient.
    # The database prevents duplicate patient codes.
    # nullable=False means a patient code must be provided.
    patient_code = db.Column(
        db.String(32),
        unique=True,
        nullable=False,
    )

    # Record when the patient entry was created.
    # timezone=True allows timezone-aware datetime values.
    # The default function generates the current UTC time
    # when a new Patient object is created.
    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    # Define the relationship between Patient and Appointment.
    # One patient can have multiple appointments.
    # back_populates connects this relationship to the
    # "patient" relationship in the Appointment model.
    #
    # passive_deletes="all" tells SQLAlchemy not to issue
    # its own foreign-key nullification or deletion updates.
    # The database handles the configured ON DELETE RESTRICT rule.
    appointments = db.relationship(
        "Appointment",
        back_populates="patient",
        passive_deletes="all",
    )