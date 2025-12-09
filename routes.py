from flask import Blueprint, request, jsonify
from models import db, Patient, Record

patient_routes = Blueprint("patient_routes", __name__)

@patient_routes.route("/patients", methods=["POST"])
def add_patient():
    data = request.json
    patient = Patient(
        name=data["name"],
        age=data["age"],
        gender=data.get("gender"),
        contact=data.get("contact"),
        medical_history=data.get("medical_history")
    )
    db.session.add(patient)
    db.session.commit()
    return jsonify({"message": "Patient added successfully"}), 

@patient_routes.route("/patients/<int:id>", methods=["GET"])
def get_patient(id):
    patient = Patient.query.get_or_404(id)
    return jsonify({
        "id": patient.id,
        "name": patient.name,
        "age": patient.age,
        "gender": patient.gender,
        "contact": patient.contact,
        "medical_history": patient.medical_history
    })

@patient_routes.route("/records", methods=["POST"])
def add_record():
    data = request.json
    record = Record(
        patient_id=data["patient_id"],
        diagnosis=data.get("diagnosis"),
        prescription=data.get("prescription"),
        lab_results=data.get("lab_results"),
        doctor_name=data.get("doctor_name")
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({"message": "Record added successfully"}), 
