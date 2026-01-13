Setup Instructions
-----------------------------------

1. Clone the repository
   git clone <repository-url>

2. Create virtual environment -->  python -m venv venv
    Activate virtual environment:
      -  venv\Scripts\activate (windows)
      -  source venv/bin/activate (Linux / Mac)

3. Install dependencies
    pip install -r requirements.txt


Database Configuration
-----------------------------------
PostgreSQL was initially planned as the primary database as mentioned in the requirements. However, due to a local PostgreSQL service and connection configuration issue, the setup could not be completed within the available time.

To ensure that all functional and security requirements were fully implemented and demonstrable, Django's default SQLite database was used during development.

>>> Running Migrations :
- python manage.py makemigrations
- python manage.py migrate

>>> Create superuser for admin access:
- python manage.py createsuperuser

>>> Running the Server:
-> Start the Django development server:
- python manage.py runserver



- Verified Data Stored in Database (Django Shell) 
-----------------------------------
- Open shell
    - python manage.py shell

- Check Patient Record
    - from patients.models import PatientRecord
      PatientRecord.objects.all()

- Fetch a specific patient
    - patient = PatientRecord.objects.get(patient_id="example-123")
      patient.full_name
      patient.birth_date

- Verifying SSN Encryption
SSN values are encrypted before being saved to the database
    - patient.ssn_encrypted




API Testing
-----------------------------------
Patient Intake API (POST)
- http://127.0.0.1:8000/api/v1/patient-intake/
-> Tested using browser
-> Rejects patients under 18 years old as per business rules
-> Accepts valid FHIR Patient JSON payloads

Patient Retrieval API (GET)
-> http://127.0.0.1:8000/api/v1/patients/example-123/
-> User must be logged in via Django Admin, Only Authenticated User Can Access this
-> Verified using browser after admin login

Authentication:
- Users are created and managed through Django Admin
- Only authenticated users can access patient retrieval endpoints



Design Decision: SSN Encryption
----------------------------------------------
SSN is highly sensitive patient information, so it was treated as Protected Health Information (PHI) and was never stored in plain text.

During patient intake, if an SSN is present in the incoming FHIR payload, it is encrypted immediately before saving to the database. For encryption, I used Fernet symmetric encryption from the cryptography library, which is a widely used and reliable approach for encrypting data at rest.

The encrypted value is stored as binary data in the database. When patient details are retrieved, the SSN is decrypted only in memory and then masked (for example, showing only the last four digits) before being returned in the API response. At no point is the full SSN exposed through the API or stored in readable form.

This approach ensures that sensitive data remains protected at rest while still allowing limited, safe access when required.


#TODO
--------
- Asynchronous Processing
Due to time constraints, background processing (sending a welcome email after successful patient intake) was not implemented. I have would integrate a task queue such as Celery with Redis to handle non-blocking background jobs in a reliable and scalable way.
- PostgreSQL Integration
PostgreSQL was planned as the primary database as per the requirements. However, due to local environment setup issues and limited time available during the test, SQLite was used to complete and validate the core functionality.
Since the application uses Django ORM, migrating to PostgreSQL would only require updating the database configuration without changes to business logic.