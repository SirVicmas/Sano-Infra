from backend.extensions import db
from backend.models import Patient


def test_register_patient(client, app):
    # Submit a new patient code.
    response = client.post(
        "/patients",
        data={"patient_code": "SANO-TEST-001"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Patient registered successfully." in response.data

    # Confirm that the patient exists in the database.
    with app.app_context():
        patient = db.session.execute(
            db.select(Patient).filter_by(
                patient_code="SANO-TEST-001"
            )
        ).scalar_one_or_none()

        assert patient is not None


def test_reject_duplicate_patient_code(client):
    # Register the patient for the first time.
    client.post(
        "/patients",
        data={"patient_code": "SANO-TEST-002"},
    )

    # Submit the same patient code again.
    response = client.post(
        "/patients",
        data={"patient_code": "SANO-TEST-002"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"This patient code already exists." in response.data
