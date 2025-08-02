import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for Medical Avatar System"""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here-change-this')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # Database Configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'postgresql://user:password@host/dbname?sslmode=require&channel_binding=require')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # External API Keys
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
    GOOGLE_CLOUD_API_KEY = os.getenv('GOOGLE_CLOUD_API_KEY')
    AZURE_COGNITIVE_API_KEY = os.getenv('AZURE_COGNITIVE_API_KEY')
    AZURE_COGNITIVE_ENDPOINT = os.getenv('AZURE_COGNITIVE_ENDPOINT')
    IBM_WATSON_API_KEY = os.getenv('IBM_WATSON_API_KEY')
    IBM_WATSON_URL = os.getenv('IBM_WATSON_URL')
    EPIC_CLIENT_ID = os.getenv('EPIC_CLIENT_ID')
    EPIC_CLIENT_SECRET = os.getenv('EPIC_CLIENT_SECRET')
    EPIC_BASE_URL = os.getenv('EPIC_BASE_URL')
    FHIR_API_KEY = os.getenv('FHIR_API_KEY')
    FHIR_BASE_URL = os.getenv('FHIR_BASE_URL')
    FDA_API_KEY = os.getenv('FDA_API_KEY')
    DRUGS_API_KEY = os.getenv('DRUGS_API_KEY')
    REALITY_CAPTURE_API_KEY = os.getenv('REALITY_CAPTURE_API_KEY')
    THREE_JS_LICENSE_KEY = os.getenv('THREE_JS_LICENSE_KEY')
    
    # Monitoring and Analytics
    SENTRY_DSN = os.getenv('SENTRY_DSN')
    GOOGLE_ANALYTICS_ID = os.getenv('GOOGLE_ANALYTICS_ID')
    
    @staticmethod
    def validate_api_keys():
        """Validate that required API keys are present"""
        required_keys = []
        optional_keys = [
            'OPENAI_API_KEY',
            'OPENROUTER_API_KEY',
            'GOOGLE_CLOUD_API_KEY', 
            'AZURE_COGNITIVE_API_KEY',
            'IBM_WATSON_API_KEY',
            'EPIC_CLIENT_ID',
            'FHIR_API_KEY',
            'FDA_API_KEY'
        ]
        
        missing_required = [key for key in required_keys if not getattr(Config, key)]
        missing_optional = [key for key in optional_keys if not getattr(Config, key)]
        
        if missing_required:
            print(f"❌ Missing required API keys: {missing_required}")
            return False
        
        if missing_optional:
            print(f"⚠️  Missing optional API keys: {missing_optional}")
            print("   Some features may be limited without these keys")
        
        return True 