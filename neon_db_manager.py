import psycopg2
from psycopg2.extras import RealDictCursor
from typing import Dict, List, Any
import json

class NeonDatabaseManager:
    def __init__(self):
        self.conn_string = "postgresql://neondb_owner:npg_X3cU1FHVgwYx@ep-billowing-heart-afnvsul2-pooler.c-2.us-west-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    
    def connect(self):
        return psycopg2.connect(self.conn_string)
    
    def create_tables(self):
        """Create all necessary tables if they don't exist"""
        with self.connect() as conn:
            with conn.cursor() as cur:
                # Patients table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS patients (
                        id SERIAL PRIMARY KEY,
                        patient_id VARCHAR(20) UNIQUE NOT NULL,
                        name VARCHAR(100) NOT NULL,
                        age INTEGER NOT NULL,
                        gender VARCHAR(10) NOT NULL,
                        date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        avatar_state JSONB
                    )
                """)
                
                # Medical Reports table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS medical_reports (
                        id SERIAL PRIMARY KEY,
                        patient_id INTEGER REFERENCES patients(id),
                        report_type VARCHAR(50) NOT NULL,
                        diagnosis TEXT NOT NULL,
                        symptoms TEXT[] DEFAULT '{}',
                        severity VARCHAR(20) NOT NULL,
                        date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        avatar_data JSONB
                    )
                """)
                
                # Medicines table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS medicines (
                        id SERIAL PRIMARY KEY,
                        name VARCHAR(100) NOT NULL,
                        active_ingredient VARCHAR(100) NOT NULL,
                        description TEXT,
                        side_effects TEXT[] DEFAULT '{}',
                        effectiveness JSONB,
                        dosage_info JSONB
                    )
                """)
                
                # Avatar States table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS avatar_states (
                        id SERIAL PRIMARY KEY,
                        patient_id INTEGER REFERENCES patients(id),
                        report_id INTEGER REFERENCES medical_reports(id),
                        state_data JSONB NOT NULL,
                        conditions TEXT[] DEFAULT '{}',
                        affected_areas JSONB,
                        symptoms TEXT[] DEFAULT '{}',
                        visual_effects TEXT[] DEFAULT '{}',
                        overall_health INTEGER NOT NULL,
                        date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                # Medicine Intakes table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS medicine_intakes (
                        id SERIAL PRIMARY KEY,
                        patient_id INTEGER REFERENCES patients(id),
                        medicine_id INTEGER REFERENCES medicines(id),
                        dosage VARCHAR(50) NOT NULL,
                        intake_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        effectiveness_rating INTEGER,
                        side_effects_observed TEXT[] DEFAULT '{}'
                    )
                """)

                # Vital Signs Monitoring table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS vital_signs (
                        id SERIAL PRIMARY KEY,
                        patient_id INTEGER REFERENCES patients(id),
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        heart_rate INTEGER,
                        blood_pressure_systolic INTEGER,
                        blood_pressure_diastolic INTEGER,
                        temperature DECIMAL(4,1),
                        respiratory_rate INTEGER,
                        oxygen_saturation INTEGER,
                        notes TEXT,
                        alert_triggered BOOLEAN DEFAULT FALSE
                    )
                """)

                # Treatment Plans table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS treatment_plans (
                        id SERIAL PRIMARY KEY,
                        patient_id INTEGER REFERENCES patients(id),
                        medical_report_id INTEGER REFERENCES medical_reports(id),
                        start_date DATE NOT NULL,
                        end_date DATE,
                        treatment_type VARCHAR(100) NOT NULL,
                        goals JSONB,
                        medications JSONB,
                        therapy_details JSONB,
                        progress_notes TEXT[] DEFAULT '{}',
                        status VARCHAR(20) DEFAULT 'active',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)

                # Medical Imaging Records table
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS medical_imaging (
                        id SERIAL PRIMARY KEY,
                        patient_id INTEGER REFERENCES patients(id),
                        medical_report_id INTEGER REFERENCES medical_reports(id),
                        image_type VARCHAR(50) NOT NULL,
                        image_date TIMESTAMP NOT NULL,
                        image_url TEXT NOT NULL,
                        findings TEXT,
                        region_scanned VARCHAR(100),
                        contrast_used BOOLEAN DEFAULT FALSE,
                        radiologist_notes JSONB,
                        avatar_mapping_data JSONB,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
                
                conn.commit()
                print("All tables created successfully!")
    
    def add_patient(self, patient_data: Dict[str, Any]) -> int:
        """Add a new patient to the database"""
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO patients (patient_id, name, age, gender)
                    VALUES (%s, %s, %s, %s)
                    RETURNING id
                """, (
                    patient_data['patient_id'],
                    patient_data['name'],
                    patient_data['age'],
                    patient_data['gender']
                ))
                patient_id = cur.fetchone()[0]
                conn.commit()
                return patient_id
    
    def update_avatar_state(self, patient_id: int, avatar_state: Dict[str, Any]):
        """Update patient's avatar state"""
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO avatar_states (
                        patient_id,
                        state_data,
                        conditions,
                        affected_areas,
                        symptoms,
                        visual_effects,
                        overall_health
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (
                    patient_id,
                    json.dumps(avatar_state),
                    avatar_state.get('conditions', []),
                    json.dumps(avatar_state.get('affected_areas', {})),
                    avatar_state.get('symptoms', []),
                    avatar_state.get('visual_effects', []),
                    avatar_state.get('overall_health', 100)
                ))
                conn.commit()
    
    def get_patient_history(self, patient_id: int) -> Dict[str, Any]:
        """Get complete patient history including medical reports and avatar states"""
        with self.connect() as conn:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                # Get patient info
                cur.execute("SELECT * FROM patients WHERE id = %s", (patient_id,))
                patient = cur.fetchone()
                
                if not patient:
                    return None
                
                # Get medical reports
                cur.execute("SELECT * FROM medical_reports WHERE patient_id = %s", (patient_id,))
                reports = cur.fetchall()
                
                # Get avatar states
                cur.execute("SELECT * FROM avatar_states WHERE patient_id = %s", (patient_id,))
                states = cur.fetchall()
                
                # Get medicine intakes
                cur.execute("""
                    SELECT mi.*, m.name as medicine_name, m.active_ingredient
                    FROM medicine_intakes mi
                    JOIN medicines m ON mi.medicine_id = m.id
                    WHERE mi.patient_id = %s
                """, (patient_id,))
                intakes = cur.fetchall()
                
                # Get vital signs
                cur.execute("SELECT * FROM vital_signs WHERE patient_id = %s ORDER BY timestamp DESC", (patient_id,))
                vitals = cur.fetchall()
                
                # Get treatment plans
                cur.execute("SELECT * FROM treatment_plans WHERE patient_id = %s ORDER BY created_at DESC", (patient_id,))
                treatments = cur.fetchall()
                
                # Get medical imaging
                cur.execute("SELECT * FROM medical_imaging WHERE patient_id = %s ORDER BY image_date DESC", (patient_id,))
                imaging = cur.fetchall()
                
                return {
                    "patient": patient,
                    "medical_reports": reports,
                    "avatar_states": states,
                    "medicine_intakes": intakes,
                    "vital_signs": vitals,
                    "treatment_plans": treatments,
                    "medical_imaging": imaging
                }
    
    def record_vital_signs(self, patient_id: int, vital_data: Dict[str, Any]):
        """Record patient's vital signs"""
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO vital_signs (
                        patient_id,
                        heart_rate,
                        blood_pressure_systolic,
                        blood_pressure_diastolic,
                        temperature,
                        respiratory_rate,
                        oxygen_saturation,
                        notes
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    patient_id,
                    vital_data.get('heart_rate'),
                    vital_data.get('blood_pressure_systolic'),
                    vital_data.get('blood_pressure_diastolic'),
                    vital_data.get('temperature'),
                    vital_data.get('respiratory_rate'),
                    vital_data.get('oxygen_saturation'),
                    vital_data.get('notes')
                ))
                conn.commit()
    
    def create_treatment_plan(self, plan_data: Dict[str, Any]) -> int:
        """Create a new treatment plan"""
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO treatment_plans (
                        patient_id,
                        medical_report_id,
                        start_date,
                        end_date,
                        treatment_type,
                        goals,
                        medications,
                        therapy_details
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    RETURNING id
                """, (
                    plan_data['patient_id'],
                    plan_data.get('medical_report_id'),
                    plan_data['start_date'],
                    plan_data.get('end_date'),
                    plan_data['treatment_type'],
                    json.dumps(plan_data.get('goals', {})),
                    json.dumps(plan_data.get('medications', {})),
                    json.dumps(plan_data.get('therapy_details', {}))
                ))
                plan_id = cur.fetchone()[0]
                conn.commit()
                return plan_id
    
    def add_medical_image(self, image_data: Dict[str, Any]) -> int:
        """Add a new medical imaging record"""
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO medical_imaging (
                        patient_id,
                        medical_report_id,
                        image_type,
                        image_date,
                        image_url,
                        findings,
                        region_scanned,
                        contrast_used,
                        radiologist_notes,
                        avatar_mapping_data
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    RETURNING id
                """, (
                    image_data['patient_id'],
                    image_data.get('medical_report_id'),
                    image_data['image_type'],
                    image_data['image_date'],
                    image_data['image_url'],
                    image_data.get('findings'),
                    image_data.get('region_scanned'),
                    image_data.get('contrast_used', False),
                    json.dumps(image_data.get('radiologist_notes', {})),
                    json.dumps(image_data.get('avatar_mapping_data', {}))
                ))
                image_id = cur.fetchone()[0]
                conn.commit()
                return image_id

def main():
    """Initialize database and create tables"""
    db = NeonDatabaseManager()
    db.create_tables()
    print("Database initialized successfully!")

if __name__ == "__main__":
    main()
