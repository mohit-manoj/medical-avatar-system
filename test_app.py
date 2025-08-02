#!/usr/bin/env python3
"""
Test script for Medical Avatar System
This script tests the basic functionality and ensures the app can start without errors.
"""

import sys
import os
import json
from datetime import datetime

def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")
    
    try:
        from flask import Flask
        print("✓ Flask imported successfully")
    except ImportError as e:
        print(f"✗ Flask import failed: {e}")
        return False
    
    try:
        from flask_sqlalchemy import SQLAlchemy
        print("✓ Flask-SQLAlchemy imported successfully")
    except ImportError as e:
        print(f"✗ Flask-SQLAlchemy import failed: {e}")
        return False
    
    try:
        from models import db, Patient, MedicalReport, Medicine, MedicineIntake
        print("✓ Database models imported successfully")
    except ImportError as e:
        print(f"✗ Database models import failed: {e}")
        return False
    
    try:
        from avatar_engine import AvatarEngine
        print("✓ AvatarEngine imported successfully")
    except ImportError as e:
        print(f"✗ AvatarEngine import failed: {e}")
        return False
    
    try:
        from medicine_effects import MedicineProcessor
        print("✓ MedicineProcessor imported successfully")
    except ImportError as e:
        print(f"✗ MedicineProcessor import failed: {e}")
        return False
    
    try:
        from database import DatabaseManager
        print("✓ DatabaseManager imported successfully")
    except ImportError as e:
        print(f"✗ DatabaseManager import failed: {e}")
        return False
    
    return True

def test_data_files():
    """Test that required data files exist"""
    print("\nTesting data files...")
    
    required_files = [
        'data/medicines_database.json',
        'data/sample_medical_reports.json'
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path} exists")
            
            # Test JSON parsing
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                print(f"✓ {file_path} contains valid JSON")
            except json.JSONDecodeError as e:
                print(f"✗ {file_path} contains invalid JSON: {e}")
                return False
        else:
            print(f"✗ {file_path} not found")
            return False
    
    return True

def test_static_files():
    """Test that required static files exist"""
    print("\nTesting static files...")
    
    required_files = [
        'static/css/style.css',
        'static/js/main.js',
        'static/js/avatar.js',
        'templates/base.html',
        'templates/dashboard.html',
        'templates/avatar.html'
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path} exists")
        else:
            print(f"✗ {file_path} not found")
            return False
    
    return True

def test_app_creation():
    """Test that Flask app can be created"""
    print("\nTesting Flask app creation...")
    
    try:
        from app import app
        print("✓ Flask app created successfully")
        
        # Test basic app configuration
        if hasattr(app, 'config'):
            print("✓ App has configuration")
        else:
            print("✗ App missing configuration")
            return False
            
        return True
    except Exception as e:
        print(f"✗ Flask app creation failed: {e}")
        return False

def test_database_models():
    """Test that database models can be instantiated"""
    print("\nTesting database models...")
    
    try:
        from models import Patient, MedicalReport, Medicine, MedicineIntake
        
        # Test Patient model
        patient = Patient(
            patient_id="TEST001",
            name="Test Patient",
            age=30,
            gender="Male"
        )
        print("✓ Patient model instantiated successfully")
        
        # Test Medicine model
        medicine = Medicine(
            name="Test Medicine",
            active_ingredient="test_ingredient",
            description="Test description"
        )
        print("✓ Medicine model instantiated successfully")
        
        # Test MedicalReport model
        report = MedicalReport(
            report_type="test",
            diagnosis="test diagnosis",
            severity="mild"
        )
        print("✓ MedicalReport model instantiated successfully")
        
        return True
    except Exception as e:
        print(f"✗ Database model test failed: {e}")
        return False

def test_avatar_engine():
    """Test that AvatarEngine can be instantiated"""
    print("\nTesting AvatarEngine...")
    
    try:
        from avatar_engine import AvatarEngine
        engine = AvatarEngine()
        print("✓ AvatarEngine instantiated successfully")
        
        # Test avatar state generation
        test_reports = []
        avatar_state = engine.generate_avatar_state(test_reports)
        
        if isinstance(avatar_state, dict):
            print("✓ Avatar state generation works")
        else:
            print("✗ Avatar state generation failed")
            return False
            
        return True
    except Exception as e:
        print(f"✗ AvatarEngine test failed: {e}")
        return False

def test_medicine_processor():
    """Test that MedicineProcessor can be instantiated"""
    print("\nTesting MedicineProcessor...")
    
    try:
        from medicine_effects import MedicineProcessor
        processor = MedicineProcessor()
        print("✓ MedicineProcessor instantiated successfully")
        
        # Test medicine database loading
        if hasattr(processor, 'medicine_db'):
            print("✓ Medicine database loaded")
        else:
            print("✗ Medicine database not loaded")
            return False
            
        return True
    except Exception as e:
        print(f"✗ MedicineProcessor test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("Medical Avatar System - Test Suite")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_data_files,
        test_static_files,
        test_app_creation,
        test_database_models,
        test_avatar_engine,
        test_medicine_processor
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        else:
            print(f"Test {test.__name__} failed!")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application should work correctly.")
        print("\nTo run the application:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run the app: python app.py")
        print("3. Open browser to: http://localhost:5000")
    else:
        print("❌ Some tests failed. Please fix the issues before running the application.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main()) 