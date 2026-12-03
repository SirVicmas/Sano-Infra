from datetime import datetime, timezone

from backend.extensions import db


class Patient(db.Model):
    __tablename__ = "patients"

    id = db.Column(db.Integer, primary_key=True)

    patient_code = db.Column(
        db.String(32),
        unique=True,
        nullable=False,
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    appointments = db.relationship(
        "Appointment",
        back_populates="patient",
        passive_deletes="all",
    )
