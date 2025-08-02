#!/usr/bin/env python3
"""
API Setup Test Script for Medical Avatar System
Tests API key configuration and external API connectivity.
"""

import requests
import json
import sys
from config import Config
from api_services import api_service

def test_config():
    """Test configuration loading"""
    print("🔧 Testing Configuration...")
    
    try:
        config = Config()
        print("✅ Configuration loaded successfully")
        
        # Check if .env file exists
        import os
        if os.path.exists('.env'):
            print("✅ .env file found")
        else:
            print("⚠️  .env file not found - using defaults")
        
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_api_validation():
    """Test API key validation"""
    print("\n🔑 Testing API Key Validation...")
    
    try:
        is_valid = api_service.validate_api_keys()
        if is_valid:
            print("✅ API key validation passed")
        else:
            print("⚠️  Some API keys are missing (this is normal)")
        
        return True
    except Exception as e:
        print(f"❌ API validation error: {e}")
        return False

def test_flask_app():
    """Test Flask application startup"""
    print("\n🌐 Testing Flask Application...")
    
    try:
        # Import and test app creation
        from app_simple import app
        
        with app.test_client() as client:
            # Test basic endpoint
            response = client.get('/')
            if response.status_code == 200:
                print("✅ Flask application working")
                return True
            else:
                print(f"❌ Flask app error: {response.status_code}")
                return False
                
    except Exception as e:
        print(f"❌ Flask app error: {e}")
        return False

def test_api_endpoints():
    """Test API endpoints"""
    print("\n📡 Testing API Endpoints...")
    
    try:
        from app_simple import app
        
        with app.test_client() as client:
            # Test API validation endpoint
            response = client.get('/api/validate_api_keys')
            if response.status_code == 200:
                data = response.get_json()
                print(f"✅ API validation endpoint: {data.get('message', 'OK')}")
            else:
                print(f"❌ API validation endpoint error: {response.status_code}")
            
            # Test medicine search endpoint
            response = client.get('/api/search_medicines?q=aspirin')
            if response.status_code == 200:
                print("✅ Medicine search endpoint working")
            else:
                print(f"❌ Medicine search endpoint error: {response.status_code}")
            
            return True
            
    except Exception as e:
        print(f"❌ API endpoint test error: {e}")
        return False

def test_external_apis():
    """Test external API connectivity"""
    print("\n🌍 Testing External APIs...")
    
    config = Config()
    
    # Test OpenRouter API (if configured)
    if config.OPENROUTER_API_KEY:
        print("🔍 Testing OpenRouter API...")
        try:
            result = api_service.analyze_medical_text("Patient has fever and headache")
            if result:
                print("✅ OpenRouter API working")
            else:
                print("❌ OpenRouter API error")
        except Exception as e:
            print(f"❌ OpenRouter API error: {e}")
    else:
        print("⚠️  OpenRouter API key not configured")
    
    # Test OpenAI API (if configured)
    if config.OPENAI_API_KEY:
        print("🔍 Testing OpenAI API...")
        try:
            result = api_service.analyze_medical_text("Patient has fever and headache")
            if result:
                print("✅ OpenAI API working")
            else:
                print("❌ OpenAI API error")
        except Exception as e:
            print(f"❌ OpenAI API error: {e}")
    else:
        print("⚠️  OpenAI API key not configured")
    
    # Test FDA API (if configured)
    if config.FDA_API_KEY:
        print("🔍 Testing FDA API...")
        try:
            result = api_service.get_medicine_info("aspirin")
            if result:
                print("✅ FDA API working")
            else:
                print("❌ FDA API error")
        except Exception as e:
            print(f"❌ FDA API error: {e}")
    else:
        print("⚠️  FDA API key not configured")

def main():
    """Main test function"""
    print("🏥 Medical Avatar System - API Setup Test")
    print("=" * 50)
    
    tests = [
        ("Configuration", test_config),
        ("API Validation", test_api_validation),
        ("Flask App", test_flask_app),
        ("API Endpoints", test_api_endpoints)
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
    
    # Test external APIs separately
    test_external_apis()
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Run: python app_simple.py")
        print("2. Open: http://localhost:5000")
        print("3. Start using the Medical Avatar System!")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\nTroubleshooting:")
        print("1. Run: python setup_api_keys.py")
        print("2. Check your .env file configuration")
        print("3. Install dependencies: pip install -r requirements.txt")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main()) 