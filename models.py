from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
class Patient(db.Model):
    __tablename__ = "patients"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10))
    contact = db.Column(db.String(50))
    medical_history = db.Column(db.Text)
class Record(db.Model):
    __tablename__ = "records"
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey("patients.id"))
    diagnosis = db.Column(db.String(200))
    prescription = db.Column(db.Text)
    lab_results = db.Column(db.Text)
    doctor_name = db.Column(db.String(100))
