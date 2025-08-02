#!/usr/bin/env python3
"""
Quick Test Script for Medical Avatar System
Tests basic functionality without external APIs.
"""

import os
import sys
import json
from pathlib import Path

def test_dependencies():
    """Test if required packages are installed"""
    print("🔧 Testing Dependencies...")
    
    required_packages = ['flask', 'requests', 'python-dotenv']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} - OK")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("   Install with: pip install -r requirements.txt")
        return False
    
    return True

def test_data_files():
    """Test if data files exist and are valid"""
    print("\n📁 Testing Data Files...")
    
    data_files = [
        'data/medicines_database.json',
        'data/app_data.json'
    ]
    
    for file_path in data_files:
        if os.path.exists(file_path):
            try:
                with open(file_path, 'r') as f:
                    json.load(f)
                print(f"✅ {file_path} - OK")
            except json.JSONDecodeError:
                print(f"❌ {file_path} - Invalid JSON")
                return False
        else:
            print(f"⚠️  {file_path} - Not found (will be created on first run)")
    
    return True

def test_templates():
    """Test if HTML templates exist"""
    print("\n📄 Testing Templates...")
    
    template_files = [
        'templates/base.html',
        'templates/dashboard.html',
        'templates/avatar.html'
    ]
    
    for template in template_files:
        if os.path.exists(template):
            print(f"✅ {template} - OK")
        else:
            print(f"❌ {template} - MISSING")
            return False
    
    return True

def test_static_files():
    """Test if static files exist"""
    print("\n🎨 Testing Static Files...")
    
    static_files = [
        'static/css/style.css',
        'static/js/main.js',
        'static/js/avatar.js'
    ]
    
    for static_file in static_files:
        if os.path.exists(static_file):
            print(f"✅ {static_file} - OK")
        else:
            print(f"❌ {static_file} - MISSING")
            return False
    
    return True

def test_flask_app():
    """Test Flask application startup"""
    print("\n🌐 Testing Flask Application...")
    
    try:
        from app_simple import app
        
        with app.test_client() as client:
            # Test dashboard endpoint
            response = client.get('/')
            if response.status_code == 200:
                print("✅ Dashboard endpoint - OK")
            else:
                print(f"❌ Dashboard endpoint - Error {response.status_code}")
                return False
            
            # Test API endpoints
            response = client.get('/api/search_medicines?q=aspirin')
            if response.status_code == 200:
                print("✅ Medicine search API - OK")
            else:
                print(f"❌ Medicine search API - Error {response.status_code}")
                return False
            
            # Test API validation endpoint
            response = client.get('/api/validate_api_keys')
            if response.status_code == 200:
                print("✅ API validation endpoint - OK")
            else:
                print(f"❌ API validation endpoint - Error {response.status_code}")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Flask app error: {e}")
        return False

def test_api_services():
    """Test API services module"""
    print("\n🔑 Testing API Services...")
    
    try:
        from config import Config
        from api_services import api_service
        
        config = Config()
        print("✅ Configuration module - OK")
        
        # Test API validation
        is_valid = api_service.validate_api_keys()
        if is_valid:
            print("✅ API validation - OK")
        else:
            print("⚠️  API validation - Some keys missing (normal)")
        
        return True
        
    except Exception as e:
        print(f"❌ API services error: {e}")
        return False

def main():
    """Main test function"""
    print("🏥 Medical Avatar System - Quick Test")
    print("=" * 50)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Data Files", test_data_files),
        ("Templates", test_templates),
        ("Static Files", test_static_files),
        ("Flask App", test_flask_app),
        ("API Services", test_api_services)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} test failed")
        except Exception as e:
            print(f"❌ {test_name} test error: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your application is ready.")
        print("\n🚀 To start the application:")
        print("1. Run: python app_simple.py")
        print("2. Open: http://localhost:5000")
        print("3. Test the buttons and simulation features")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
        print("\n🔧 Common fixes:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run setup: python setup_api_keys.py")
        print("3. Check file permissions and paths")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main()) 