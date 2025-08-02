#!/usr/bin/env python3
"""
API Key Setup Script for Medical Avatar System
This script helps you configure API keys for external services.
"""

import os
import sys
from pathlib import Path

def create_env_file():
    """Create .env file with API key placeholders"""
    env_content = """# Medical Avatar System - Environment Configuration
# Fill in your actual API keys below

# Flask Configuration
SECRET_KEY=your-secret-key-here-change-this-to-a-random-string
FLASK_ENV=development
FLASK_DEBUG=True

# Database Configuration
DATABASE_URL=sqlite:///medical_avatar.db

# External API Keys (for enhanced features)

# OpenAI API (for AI-powered medical analysis)
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your-openai-api-key-here

# OpenRouter API (alternative to OpenAI, access to multiple AI models)
# Get from: https://openrouter.ai/
OPENROUTER_API_KEY=your-openrouter-api-key-here

# Google Cloud Vision API (for medical image analysis)
# Get from: https://console.cloud.google.com/apis/credentials
GOOGLE_CLOUD_API_KEY=your-google-cloud-api-key-here

# Azure Cognitive Services (for medical text analysis)
# Get from: https://portal.azure.com/#blade/Microsoft_Azure_ProjectOxford/ProjectOxfordBrowseBlade
AZURE_COGNITIVE_API_KEY=your-azure-api-key-here
AZURE_COGNITIVE_ENDPOINT=https://your-resource.cognitiveservices.azure.com/

# IBM Watson Health (for medical insights)
# Get from: https://cloud.ibm.com/apis/watson-health
IBM_WATSON_API_KEY=your-ibm-watson-api-key-here
IBM_WATSON_URL=https://your-service.watsonplatform.net/

# Epic EHR Integration (for hospital systems)
# Get from: Your Epic system administrator
EPIC_CLIENT_ID=your-epic-client-id
EPIC_CLIENT_SECRET=your-epic-client-secret
EPIC_BASE_URL=https://your-epic-instance.com/

# FHIR API (for healthcare data standards)
# Get from: Your FHIR server administrator
FHIR_API_KEY=your-fhir-api-key-here
FHIR_BASE_URL=https://your-fhir-server.com/

# Medicine Database APIs
# FDA API: https://open.fda.gov/apis/
FDA_API_KEY=your-fda-api-key-here
# Drugs API: https://drugs.com/api/
DRUGS_API_KEY=your-drugs-api-key-here

# 3D Avatar Enhancement APIs
# RealityCapture: https://www.capturingreality.com/
REALITY_CAPTURE_API_KEY=your-reality-capture-api-key
# Three.js License: https://threejs.org/
THREE_JS_LICENSE_KEY=your-three-js-license-key

# Monitoring and Analytics
# Sentry: https://sentry.io/
SENTRY_DSN=your-sentry-dsn-here
# Google Analytics: https://analytics.google.com/
GOOGLE_ANALYTICS_ID=your-ga-id-here
"""
    
    env_file = Path('.env')
    if env_file.exists():
        print("⚠️  .env file already exists. Backing up to .env.backup")
        env_file.rename('.env.backup')
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Created .env file with API key placeholders")
    print("📝 Edit .env file to add your actual API keys")

def show_api_key_instructions():
    """Show instructions for obtaining API keys"""
    print("\n" + "="*60)
    print("🔑 API KEY SETUP INSTRUCTIONS")
    print("="*60)
    
    instructions = {
        "OpenAI API": {
            "url": "https://platform.openai.com/api-keys",
            "description": "For AI-powered medical text analysis",
            "cost": "Pay-per-use ($0.002/1K tokens)",
            "required": False,
            "steps": [
                "1. Go to https://platform.openai.com/api-keys",
                "2. Sign up or log in to your account",
                "3. Click 'Create new secret key'",
                "4. Copy the key (starts with 'sk-')",
                "5. Add to .env file: OPENAI_API_KEY=sk-your-key-here"
            ]
        },
        "OpenRouter API": {
            "url": "https://openrouter.ai/",
            "description": "Alternative to OpenAI, access to multiple AI models",
            "cost": "Pay-per-use (often cheaper than OpenAI)",
            "required": False,
            "steps": [
                "1. Go to https://openrouter.ai/",
                "2. Sign up or log in to your account",
                "3. Go to API Keys in dashboard",
                "4. Click 'Create API Key'",
                "5. Copy the key (starts with 'sk-or-')",
                "6. Add to .env file: OPENROUTER_API_KEY=sk-or-your-key-here"
            ]
        },
        "FDA API": {
            "url": "https://open.fda.gov/apis/",
            "description": "For medicine information database",
            "cost": "FREE",
            "required": False,
            "steps": [
                "1. Go to https://open.fda.gov/apis/",
                "2. Register for a free API key",
                "3. Copy the API key",
                "4. Add to .env file: FDA_API_KEY=your-key-here"
            ]
        },
        "Google Cloud Vision": {
            "url": "https://console.cloud.google.com/apis/credentials",
            "description": "For medical image analysis",
            "cost": "Free tier available",
            "required": False,
            "steps": [
                "1. Go to https://console.cloud.google.com/apis/credentials",
                "2. Create a new project",
                "3. Enable Vision API",
                "4. Create credentials (API key)",
                "5. Add to .env file: GOOGLE_CLOUD_API_KEY=your-key-here"
            ]
        }
    }
    
    for service, info in instructions.items():
        print(f"\n📋 {service}")
        print(f"   Description: {info['description']}")
        print(f"   URL: {info['url']}")
        print(f"   Cost: {info['cost']}")
        print(f"   Required: {'Yes' if info['required'] else 'No'}")
        print("   Setup Steps:")
        for step in info['steps']:
            print(f"   {step}")

def validate_setup():
    """Validate the current setup"""
    try:
        from config import Config
        
        print("\n" + "="*60)
        print("🔍 VALIDATING SETUP")
        print("="*60)
        
        config = Config()
        validation_result = config.validate_api_keys()
        
        if validation_result:
            print("✅ Setup validation passed")
        else:
            print("❌ Setup validation failed")
        
        return validation_result
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("   Make sure to install dependencies: pip install -r requirements.txt")
        return False

def main():
    """Main setup function"""
    print("🏥 Medical Avatar System - API Key Setup")
    print("="*60)
    
    # Create .env file
    create_env_file()
    
    # Show instructions
    show_api_key_instructions()
    
    # Validate setup
    validate_setup()
    
    print("\n" + "="*60)
    print("✅ Setup complete!")
    print("\nNext steps:")
    print("1. Edit .env file with your API keys (optional)")
    print("2. Install dependencies: pip install -r requirements.txt")
    print("3. Run: python app_simple.py")
    print("4. Access: http://localhost:5000")
    print("\nNote: The system works without API keys, but some features will be limited.")
    print("\n🔧 To test the setup:")
    print("   python test_api_setup.py")

if __name__ == "__main__":
    main() 