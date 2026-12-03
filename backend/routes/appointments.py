
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from backend.extensions import db
from backend.models import Appointment, Patient

# Group appointment-related routes.
appointments_bp = Blueprint("appointments", __name__)

# Define the timezone used by users.
EAT = ZoneInfo("Africa/Nairobi")


@appointments_bp.route("/appointments", methods=["GET", "POST"])
def create_appointment():
    # Process the submitted form.
    if request.method == "POST":
        patient_code = request.form.get("patient_code", "").strip()
        clinic = request.form.get("clinic", "").strip()
        scheduled_at_input = request.form.get("scheduled_at", "").strip()

        # Check that all required values exist.
        if not patient_code or not clinic or not scheduled_at_input:
            flash("All fields are required.", "error")
            return redirect(url_for("appointments.create_appointment"))

        # Find the patient by their patient code.
        patient = db.session.execute(
            db.select(Patient).filter_by(patient_code=patient_code)
        ).scalar_one_or_none()

        # Reject appointment requests for unknown patients.
        if patient is None:
            flash("Patient code does not exist.", "error")
            return redirect(url_for("appointments.create_appointment"))

        # Convert the browser's date and time text into a Python datetime.
        try:
            local_time = datetime.strptime(
                scheduled_at_input,
                "%Y-%m-%dT%H:%M",
            )
        except ValueError:
            flash("Enter a valid appointment date and time.", "error")
            return redirect(url_for("appointments.create_appointment"))

        # Interpret the submitted time as East Africa Time.
        local_time = local_time.replace(tzinfo=EAT)

        # Reject appointments that are in the past.
        if local_time <= datetime.now(EAT):
            flash("Appointment must be in the future.", "error")
            return redirect(url_for("appointments.create_appointment"))

        # Convert the appointment time to UTC before storing it.
        scheduled_at_utc = local_time.astimezone(timezone.utc)

        # Create the appointment record.
        appointment = Appointment(
            patient_id=patient.id,
            clinic=clinic,
            scheduled_at=scheduled_at_utc,
        )

        # Save the appointment in the database.
        db.session.add(appointment)
        db.session.commit()

        # Notify the user that the appointment was created successfully.
        flash("Appointment created successfully.", "success")
        return redirect(url_for("appointments.create_appointment"))

    # Display the appointment form.
    return render_template("appointments.html")
