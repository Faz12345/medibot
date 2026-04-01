from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from app.models import db, Patient

patients_bp = Blueprint('patients', __name__)

@patients_bp.route('/patients', methods=['GET'])
@jwt_required()
def get_patients():
    patients = Patient.query.order_by(Patient.name).all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'email': p.email,
        'phone': p.phone,
        'visits': p.visits,
        'created_at': p.created_at.isoformat()
    } for p in patients])

@patients_bp.route('/patients/<int:patient_id>', methods=['DELETE'])
@jwt_required()
def delete_patient(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    db.session.delete(patient)
    db.session.commit()
    return jsonify({'message': 'Patient and appointments deleted'})
