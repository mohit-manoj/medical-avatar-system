from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Patient(db.Model):
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    avatar_state = db.Column(db.JSON, nullable=True)  # Store avatar state as JSON
    
    # Relationships
    medical_reports = db.relationship('MedicalReport', backref='patient', lazy=True)
    medicine_intakes = db.relationship('MedicineIntake', backref='patient', lazy=True)
    
    def __repr__(self):
        return f'<Patient {self.name}>'

class MedicalReport(db.Model):
    __tablename__ = 'medical_reports'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    report_type = db.Column(db.String(50), nullable=False)  # 'blood_test', 'x_ray', 'diagnosis', etc.
    diagnosis = db.Column(db.Text, nullable=False)
    symptoms = db.Column(db.ARRAY(db.String), nullable=True)  # Using PostgreSQL native array
    severity = db.Column(db.String(20), nullable=False)  # 'mild', 'moderate', 'severe'
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    avatar_data = db.Column(db.JSON, nullable=True)  # Store avatar-related data
    
    def __repr__(self):
        return f'<MedicalReport {self.report_type}: {self.diagnosis}>'

class Medicine(db.Model):
    __tablename__ = 'medicines'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    active_ingredient = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    side_effects = db.Column(db.ARRAY(db.String), nullable=True)  # Using PostgreSQL native array
    effectiveness = db.Column(db.JSON, nullable=True)  # Using PostgreSQL native JSON
    dosage_info = db.Column(db.JSON, nullable=True)  # Store structured dosage information
    
    # Relationships
    intakes = db.relationship('MedicineIntake', backref='medicine', lazy=True)
    
    def __repr__(self):
        return f'<Medicine {self.name}>'

class AvatarState(db.Model):
    __tablename__ = 'avatar_states'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    report_id = db.Column(db.Integer, db.ForeignKey('medical_reports.id'), nullable=True)
    state_data = db.Column(db.JSON, nullable=False)  # Full avatar state as JSON
    conditions = db.Column(db.ARRAY(db.String), nullable=True)
    affected_areas = db.Column(db.JSON, nullable=True)
    symptoms = db.Column(db.ARRAY(db.String), nullable=True)
    visual_effects = db.Column(db.ARRAY(db.String), nullable=True)
    overall_health = db.Column(db.Integer, nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<AvatarState for patient {self.patient_id}>'
    
    def __repr__(self):
        return f'<Medicine {self.name}>'

class MedicineIntake(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicine.id'), nullable=False)
    dosage = db.Column(db.String(50), nullable=False)
    date_taken = db.Column(db.DateTime, default=datetime.utcnow)
    effects_observed = db.Column(db.Text, nullable=True)  # JSON string of observed effects
    
    def __repr__(self):
        return f'<MedicineIntake {self.medicine.name} for {self.patient.name}>'
