from backend.extensions import db


class Appointment(db.Model):
    __tablename__ = "appointments"

    __table_args__ = (
        db.CheckConstraint(
            "status IN ('scheduled', 'confirmed', 'completed', 'cancelled')",
            name="ck_appointments_status",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(
        db.Integer,
        db.ForeignKey("patients.id", ondelete="RESTRICT"),
        nullable=False,
    )

    clinic = db.Column(db.String(100), nullable=False)

    scheduled_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        server_default="scheduled",
    )

    patient = db.relationship(
        "Patient",
        back_populates="appointments",
    )
