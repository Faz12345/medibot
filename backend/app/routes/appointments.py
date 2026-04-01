from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.models import db, Patient, Appointment
from datetime import date
import re

appointments_bp = Blueprint('appointments', __name__)

@appointments_bp.route('/appointments', methods=['GET'])
@jwt_required()
def get_appointments():
    appointments = Appointment.query.order_by(
        Appointment.date, Appointment.time_slot
    ).all()
    
    return jsonify([{
        'id': a.id,
        'patient_id': a.patient_id,
        'patient_name': a.patient.name,
        'date': a.date.isoformat(),
        'time': a.time_slot,
        'treatment': a.treatment_type,
        'notes': a.notes,
        'status': a.status,
        'created_at': a.created_at.isoformat()
    } for a in appointments])

@appointments_bp.route('/appointments', methods=['POST'])
@jwt_required()
def create_appointment():
    data = request.get_json()
    
    # Validation
    if date.fromisoformat(data['date']) < date.today():
        return jsonify({'error': 'Cannot book past dates'}), 400
    
    # Find or create patient
    patient = Patient.query.filter(
        (Patient.email == data['email']) | (Patient.phone == data['phone'])
    ).first()
    
    if not patient:
        patient = Patient(
            name=data['name'],
            email=data['email'],
            phone=data['phone']
        )
        db.session.add(patient)
    
    # Check slot availability
    existing = Appointment.query.filter_by(
        date=date.fromisoformat(data['date']),
        time_slot=data['time']
    ).first()
    
    if existing:
        return jsonify({'error': 'Time slot already booked'}), 409
    
    appointment = Appointment(
        patient_id=patient.id,
        date=date.fromisoformat(data['date']),
        time_slot=data['time'],
        treatment_type=data['treatment'],
        notes=data.get('notes', '')
    )
    
    db.session.add(appointment)
    patient.visits += 1
    db.session.commit()
    
    return jsonify({'message': 'Appointment created', 'id': appointment.id}), 201

@appointments_bp.route('/appointments/<int:apt_id>/status', methods=['PATCH'])
@jwt_required()
def update_status(apt_id):
    apt = Appointment.query.get_or_404(apt_id)
    data = request.get_json()
    apt.status = data['status']
    db.session.commit()
    return jsonify({'message': 'Status updated', 'status': apt.status})

@appointments_bp.route('/appointments/<int:apt_id>', methods=['DELETE'])
@jwt_required()
def delete_appointment(apt_id):
    apt = Appointment.query.get_or_404(apt_id)
    db.session.delete(apt)
    db.session.commit()
    return jsonify({'message': 'Appointment deleted'})
