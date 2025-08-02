from flask import Flask, render_template, request, jsonify, redirect, url_for
from datetime import datetime
import json
import os
from avatar_engine import AvatarEngine
from medicine_effects import MedicineProcessor
from database import init_db, get_db_manager
from models import db, Patient, MedicalReport, Medicine, MedicineIntake

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///medical_avatar.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
init_db(app)
db_manager = get_db_manager()

# Initialize engines
avatar_engine = AvatarEngine()
medicine_processor = MedicineProcessor()

@app.route('/')
def dashboard():
    patients = Patient.query.all()
    return render_template('dashboard.html', patients=patients)

@app.route('/patient/<int:patient_id>')
def patient_avatar(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    reports = MedicalReport.query.filter_by(patient_id=patient_id).all()
    medicines = Medicine.query.all()
    
    # Generate avatar state based on medical reports
    avatar_state = avatar_engine.generate_avatar_state(reports)
    
    return render_template('avatar.html', 
                         patient=patient, 
                         reports=reports, 
                         medicines=medicines,
                         avatar_state=avatar_state)

@app.route('/api/search_medicines')
def search_medicines():
    query = request.args.get('q', '')
    medicines = Medicine.query.filter(
        Medicine.name.contains(query) | 
        Medicine.active_ingredient.contains(query)
    ).limit(10).all()
    
    return jsonify([{
        'id': m.id,
        'name': m.name,
        'active_ingredient': m.active_ingredient,
        'description': m.description,
        'side_effects': m.get_side_effects_list()
    } for m in medicines])

@app.route('/api/simulate_medicine', methods=['POST'])
def simulate_medicine():
    data = request.get_json()
    patient_id = data.get('patient_id')
    medicine_id = data.get('medicine_id')
    
    patient = Patient.query.get_or_404(patient_id)
    medicine = Medicine.query.get_or_404(medicine_id)
    
    # Process medicine effects on avatar
    effects = medicine_processor.simulate_effects(patient, medicine)
    
    # Record medicine intake
    intake = MedicineIntake(
        patient_id=patient_id,
        medicine_id=medicine_id,
        dosage=data.get('dosage', '1 tablet'),
        date_taken=datetime.now()
    )
    db.session.add(intake)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'effects': effects,
        'message': f'Simulated {medicine.name} intake for {patient.name}'
    })

@app.route('/api/add_medical_report', methods=['POST'])
def add_medical_report():
    data = request.get_json()
    
    report = MedicalReport(
        patient_id=data['patient_id'],
        report_type=data['report_type'],
        diagnosis=data['diagnosis'],
        symptoms=','.join(data['symptoms']),
        severity=data['severity'],
        date_created=datetime.now()
    )
    
    db.session.add(report)
    db.session.commit()
    
    # Update avatar state
    reports = MedicalReport.query.filter_by(patient_id=data['patient_id']).all()
    avatar_state = avatar_engine.generate_avatar_state(reports)
    
    return jsonify({
        'success': True,
        'avatar_state': avatar_state,
        'message': 'Medical report added successfully'
    })

@app.route('/api/avatar_state/<int:patient_id>')
def get_avatar_state(patient_id):
    reports = MedicalReport.query.filter_by(patient_id=patient_id).all()
    avatar_state = avatar_engine.generate_avatar_state(reports)
    return jsonify(avatar_state)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
