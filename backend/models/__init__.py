# Import the Appointment model so it can be accessed
# through the backend.models package.
from backend.models.appointment import Appointment

# Import the Patient model so it can also be accessed
# through the backend.models package.
from backend.models.patient import Patient

# Define the public names exposed by this package.
# This allows other modules to import the models using:
# from backend.models import Appointment, Patient
__all__ = ["Appointment", "Patient"]