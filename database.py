import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import db, Patient, MedicalReport, Medicine, MedicineIntake, AvatarState

class DatabaseManager:
    def __init__(self):
        self.db_uri = 'postgresql://neondb_owner:npg_X3cU1FHVgwYx@ep-billowing-heart-afnvsul2-pooler.c-2.us-west-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require'
        self.engine = create_engine(self.db_uri)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def load_sample_data(self):
        """Load sample data from JSON files"""
        try:
            # Load medicines data
            medicines_file = "data/medicines_database.json"
            if os.path.exists(medicines_file):
                with open(medicines_file, 'r', encoding='utf-8') as f:
                    medicines_data = json.load(f)
                    self._load_medicines(medicines_data)
            
            # Load sample medical reports
            reports_file = "data/sample_medical_reports.json"
            if os.path.exists(reports_file):
                with open(reports_file, 'r', encoding='utf-8') as f:
                    reports_data = json.load(f)
                    self._load_medical_reports(reports_data)
                    
        except Exception as e:
            print(f"Error loading sample data: {e}")
    
    def _load_medicines(self, medicines_data: List[Dict]):
        """Load medicines data into database"""
        for medicine_data in medicines_data:
            medicine = Medicine(
                name=medicine_data.get('name', ''),
                active_ingredient=medicine_data.get('active_ingredient', ''),
                description=medicine_data.get('description', ''),
                side_effects=','.join(medicine_data.get('side_effects', [])),
                effectiveness=json.dumps(medicine_data.get('effectiveness', {})),
                dosage_info=medicine_data.get('dosage_info', '')
            )
            db.session.add(medicine)
        
        try:
            db.session.commit()
            print(f"Loaded {len(medicines_data)} medicines into database")
        except Exception as e:
            db.session.rollback()
            print(f"Error loading medicines: {e}")
    
    def _load_medical_reports(self, reports_data: List[Dict]):
        """Load medical reports data into database"""
        for report_data in reports_data:
            # First ensure patient exists
            patient = Patient.query.filter_by(patient_id=report_data.get('patient_id')).first()
            if not patient:
                patient = Patient(
                    patient_id=report_data.get('patient_id', ''),
                    name=report_data.get('patient_name', ''),
                    age=report_data.get('patient_age', 0),
                    gender=report_data.get('patient_gender', '')
                )
                db.session.add(patient)
                db.session.flush()  # Get the patient ID
            
            report = MedicalReport(
                patient_id=patient.id,
                report_type=report_data.get('report_type', ''),
                diagnosis=report_data.get('diagnosis', ''),
                symptoms=','.join(report_data.get('symptoms', [])),
                severity=report_data.get('severity', 'mild')
            )
            db.session.add(report)
        
        try:
            db.session.commit()
            print(f"Loaded {len(reports_data)} medical reports into database")
        except Exception as e:
            db.session.rollback()
            print(f"Error loading medical reports: {e}")
    
    def get_patient_by_id(self, patient_id: str) -> Optional[Patient]:
        """Get patient by patient_id"""
        return Patient.query.filter_by(patient_id=patient_id).first()
    
    def get_patient_medical_reports(self, patient_id: str) -> List[MedicalReport]:
        """Get all medical reports for a patient"""
        patient = self.get_patient_by_id(patient_id)
        if patient:
            return MedicalReport.query.filter_by(patient_id=patient.id).all()
        return []
    
    def get_patient_medicine_intakes(self, patient_id: str) -> List[MedicineIntake]:
        """Get all medicine intakes for a patient"""
        patient = self.get_patient_by_id(patient_id)
        if patient:
            return MedicineIntake.query.filter_by(patient_id=patient.id).all()
        return []
    
    def get_medicine_by_name(self, name: str) -> Optional[Medicine]:
        """Get medicine by name"""
        return Medicine.query.filter_by(name=name).first()
    
    def add_medicine_intake(self, patient_id: str, medicine_name: str, 
                           dosage: str, effects_observed: Dict = None) -> bool:
        """Add a new medicine intake record"""
        try:
            patient = self.get_patient_by_id(patient_id)
            medicine = self.get_medicine_by_name(medicine_name)
            
            if not patient or not medicine:
                return False
            
            intake = MedicineIntake(
                patient_id=patient.id,
                medicine_id=medicine.id,
                dosage=dosage,
                effects_observed=json.dumps(effects_observed) if effects_observed else None
            )
            
            db.session.add(intake)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            print(f"Error adding medicine intake: {e}")
            return False
    
    def get_all_medicines(self) -> List[Medicine]:
        """Get all medicines in the database"""
        return Medicine.query.all()
    
    def get_all_patients(self) -> List[Patient]:
        """Get all patients in the database"""
        return Patient.query.all()
    
    def create_patient(self, patient_id: str, name: str, age: int, gender: str) -> Optional[Patient]:
        """Create a new patient"""
        try:
            patient = Patient(
                patient_id=patient_id,
                name=name,
                age=age,
                gender=gender
            )
            db.session.add(patient)
            db.session.commit()
            return patient
        except Exception as e:
            db.session.rollback()
            print(f"Error creating patient: {e}")
            return None
    
    def add_medical_report(self, patient_id: str, report_type: str, diagnosis: str,
                          symptoms: List[str], severity: str) -> Optional[MedicalReport]:
        """Add a new medical report"""
        try:
            patient = self.get_patient_by_id(patient_id)
            if not patient:
                return None
            
            report = MedicalReport(
                patient_id=patient.id,
                report_type=report_type,
                diagnosis=diagnosis,
                symptoms=','.join(symptoms),
                severity=severity
            )
            
            db.session.add(report)
            db.session.commit()
            return report
        except Exception as e:
            db.session.rollback()
            print(f"Error adding medical report: {e}")
            return None

# Global database manager instance
db_manager = DatabaseManager()

def init_db(app):
    """Initialize database with Flask app"""
    db.init_app(app)
    with app.app_context():
        db.create_all()
        # Load sample data if database is empty
        if Patient.query.count() == 0:
            db_manager.load_sample_data()

def get_db_manager() -> DatabaseManager:
    """Get the global database manager instance"""
    return db_manager
