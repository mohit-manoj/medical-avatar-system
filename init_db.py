from flask import Flask
from models import db, Patient, MedicalReport, Medicine, MedicineIntake, AvatarState
from config import Config

def init_db():
    """Initialize the PostgreSQL database with all tables"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")

if __name__ == '__main__':
    init_db()
