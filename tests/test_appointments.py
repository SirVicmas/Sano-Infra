from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from backend.extensions import db
from backend.models import Appointment, Patient


EAT = ZoneInfo("Africa/Nairobi")


def test_create_appointment(client, app):
    # Create a patient for the appointment.
    with app.app_context():
        patient = Patient(patient_code="SANO-TEST-003")
        db.session.add(patient)
        db.session.commit()

    # Choose a future appointment time in East Africa Time.
    future_time = datetime.now(EAT) + timedelta(days=2)

    response = client.post(
        "/appointments",
        data={
            "patient_code": "SANO-TEST-003",
            "clinic": "General Clinic",
            "scheduled_at": future_time.strftime("%Y-%m-%dT%H:%M"),
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Appointment created successfully." in response.data

    # Confirm that the appointment was saved.
    with app.app_context():
        appointment = db.session.execute(
            db.select(Appointment)
        ).scalar_one_or_none()

        assert appointment is not None
        assert appointment.clinic == "General Clinic"


def test_reject_unknown_patient(client):
    future_time = datetime.now(EAT) + timedelta(days=2)

    response = client.post(
        "/appointments",
        data={
            "patient_code": "SANO-UNKNOWN",
            "clinic": "General Clinic",
            "scheduled_at": future_time.strftime("%Y-%m-%dT%H:%M"),
        },
        follow_redirects=True,
    )

    assert b"Patient code does not exist." in response.data


def test_reject_past_appointment(client, app):
    # Create a valid patient.
    with app.app_context():
        patient = Patient(patient_code="SANO-TEST-004")
        db.session.add(patient)
        db.session.commit()

    past_time = datetime.now(EAT) - timedelta(days=1)

    response = client.post(
        "/appointments",
        data={
            "patient_code": "SANO-TEST-004",
            "clinic": "General Clinic",
            "scheduled_at": past_time.strftime("%Y-%m-%dT%H:%M"),
        },
        follow_redirects=True,
    )

    assert b"Appointment must be in the future." in response.data


def test_reject_long_clinic_name(client, app):
    # Create a valid patient.
    with app.app_context():
        patient = Patient(patient_code="SANO-TEST-005")
        db.session.add(patient)
        db.session.commit()

    future_time = datetime.now(EAT) + timedelta(days=2)

    response = client.post(
        "/appointments",
        data={
            "patient_code": "SANO-TEST-005",
            "clinic": "A" * 101,
            "scheduled_at": future_time.strftime("%Y-%m-%dT%H:%M"),
        },
        follow_redirects=True,
    )

    assert b"Clinic name must be 100 characters or less." in response.data


def test_update_appointment_status(client, app):
    # Create a patient and an appointment.
    with app.app_context():
        patient = Patient(patient_code="SANO-TEST-006")
        db.session.add(patient)
        db.session.flush()

        appointment = Appointment(
            patient_id=patient.id,
            clinic="General Clinic",
            scheduled_at=datetime.now(timezone.utc) + timedelta(days=2),
        )
        db.session.add(appointment)
        db.session.commit()

        appointment_id = appointment.id

    # Change the appointment status.
    response = client.post(
        f"/appointments/{appointment_id}/status",
        data={"status": "confirmed"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Appointment status updated successfully." in response.data

    # Confirm that the database contains the new status.
    with app.app_context():
        appointment = db.session.get(Appointment, appointment_id)
        assert appointment.status == "confirmed"
