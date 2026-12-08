from backend.extensions import db


# Define the Appointment database model.
# SQLAlchemy maps this Python class to a database table.
class Appointment(db.Model):
    # Set the database table name explicitly.
    __tablename__ = "appointments"

    # Define database-level constraints for this table.
    __table_args__ = (
        # Only allow the four defined appointment statuses.
        # The database rejects values outside this list.
        db.CheckConstraint(
            "status IN ('scheduled', 'confirmed', 'completed', 'cancelled')",
            name="ck_appointments_status",
        ),
    )

    # Primary key. Each appointment has a unique integer ID.
    id = db.Column(db.Integer, primary_key=True)

    # Foreign key linking the appointment to a patient.
    # RESTRICT prevents deleting a patient while appointments
    # still reference that patient.
    # nullable=False means every appointment must have a patient.
    patient_id = db.Column(
        db.Integer,
        db.ForeignKey("patients.id", ondelete="RESTRICT"),
        nullable=False,
    )

    # Name of the clinic where the appointment will take place.
    # Limit the value to 100 characters and require it.
    clinic = db.Column(db.String(100), nullable=False)

    # Date and time of the appointment.
    # timezone=True allows timezone-aware datetime values.
    # A value must be provided when creating an appointment.
    scheduled_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
    )

    # Appointment status.
    # Require a value and default to "scheduled" at the database level
    # when no status is supplied.
    status = db.Column(
        db.String(20),
        nullable=False,
        server_default="scheduled",
    )

    # Define the ORM relationship to the Patient model.
    # back_populates connects this relationship to the matching
    # "appointments" relationship on the Patient model.
    # This allows navigation between a patient and their appointments.
    patient = db.relationship(
        "Patient",
        back_populates="appointments",
    )