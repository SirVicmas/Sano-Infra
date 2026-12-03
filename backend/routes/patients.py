from flask import Blueprint, flash, redirect, render_template, request, url_for

from backend.extensions import db
from backend.models import Patient

patients_bp = Blueprint("patients", __name__)


@patients_bp.route("/patients", methods=["GET", "POST"])
def register_patient():
    if request.method == "POST":
        patient_code = request.form.get("patient_code", "").strip()

        if not patient_code:
            flash("Patient code is required.", "error")
            return redirect(url_for("patients.register_patient"))

        existing_patient = db.session.execute(
            db.select(Patient).filter_by(patient_code=patient_code)
        ).scalar_one_or_none()

        if existing_patient:
            flash("This patient code already exists.", "error")
            return redirect(url_for("patients.register_patient"))

        patient = Patient(patient_code=patient_code)

        db.session.add(patient)
        db.session.commit()

        flash("Patient registered successfully.", "success")
        return redirect(url_for("patients.register_patient"))

        # Get all registered patients from the database.
    patients = db.session.execute(
        db.select(Patient).order_by(Patient.id)
    ).scalars().all()

    # Display the registration form and patient list.
    return render_template("patients.html", patients=patients)