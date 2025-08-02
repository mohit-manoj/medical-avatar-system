import requests
import json
import logging
from typing import Dict, List, Optional
from config import Config

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class APIService:
    """Service class for handling external API integrations"""
    
    def __init__(self):
        self.config = Config()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Medical-Avatar-System/1.0'
        })
    
    def validate_api_keys(self) -> bool:
        """Validate that API keys are properly configured"""
        return self.config.validate_api_keys()
    
    def get_medicine_info(self, medicine_name: str) -> Optional[Dict]:
        """Get detailed medicine information from FDA API"""
        if not self.config.FDA_API_KEY:
            logger.warning("FDA API key not configured")
            return None
        
        try:
            url = "https://api.fda.gov/drug/label.json"
            params = {
                'api_key': self.config.FDA_API_KEY,
                'search': f'generic_name:"{medicine_name}"',
                'limit': 1
            }
            
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            if data.get('results'):
                return data['results'][0]
            
            return None
            
        except requests.RequestException as e:
            logger.error(f"FDA API error: {e}")
            return None
    
    def analyze_medical_text(self, text: str) -> Optional[Dict]:
        """Analyze medical text using OpenRouter, OpenAI, or Azure Cognitive Services"""
        if self.config.OPENROUTER_API_KEY:
            return self._analyze_with_openrouter(text)
        elif self.config.OPENAI_API_KEY:
            return self._analyze_with_openai(text)
        elif self.config.AZURE_COGNITIVE_API_KEY:
            return self._analyze_with_azure(text)
        else:
            logger.warning("No AI analysis API keys configured")
            return None
    
    def _analyze_with_openrouter(self, text: str) -> Optional[Dict]:
        """Analyze medical text using OpenRouter API"""
        try:
            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = {
                'Authorization': f'Bearer {self.config.OPENROUTER_API_KEY}',
                'Content-Type': 'application/json',
                'HTTP-Referer': 'https://medical-avatar-system.com',
                'X-Title': 'Medical Avatar System'
            }
            
            payload = {
                'model': 'anthropic/claude-3.5-sonnet',  # You can change this to any model
                'messages': [
                    {
                        'role': 'system',
                        'content': 'You are a medical AI assistant. Analyze the following medical text and extract key information about symptoms, conditions, and severity. Provide a structured analysis with clear medical insights.'
                    },
                    {
                        'role': 'user',
                        'content': text
                    }
                ],
                'max_tokens': 500,
                'temperature': 0.3
            }
            
            response = self.session.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return {
                'analysis': result['choices'][0]['message']['content'],
                'model': 'openrouter-claude-3.5-sonnet'
            }
            
        except requests.RequestException as e:
            logger.error(f"OpenRouter API error: {e}")
            return None

    def _analyze_with_openai(self, text: str) -> Optional[Dict]:
        """Analyze medical text using OpenAI API"""
        try:
            url = "https://api.openai.com/v1/chat/completions"
            headers = {
                'Authorization': f'Bearer {self.config.OPENAI_API_KEY}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                'model': 'gpt-4',
                'messages': [
                    {
                        'role': 'system',
                        'content': 'You are a medical AI assistant. Analyze the following medical text and extract key information about symptoms, conditions, and severity.'
                    },
                    {
                        'role': 'user',
                        'content': text
                    }
                ],
                'max_tokens': 500,
                'temperature': 0.3
            }
            
            response = self.session.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return {
                'analysis': result['choices'][0]['message']['content'],
                'model': 'openai-gpt-4'
            }
            
        except requests.RequestException as e:
            logger.error(f"OpenAI API error: {e}")
            return None
    
    def _analyze_with_azure(self, text: str) -> Optional[Dict]:
        """Analyze medical text using Azure Cognitive Services"""
        if not self.config.AZURE_COGNITIVE_ENDPOINT:
            return None
            
        try:
            url = f"{self.config.AZURE_COGNITIVE_ENDPOINT}/text/analytics/v3.2-preview.1/entities/health"
            headers = {
                'Ocp-Apim-Subscription-Key': self.config.AZURE_COGNITIVE_API_KEY,
                'Content-Type': 'application/json'
            }
            
            payload = {
                'documents': [
                    {
                        'id': '1',
                        'text': text
                    }
                ]
            }
            
            response = self.session.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            return {
                'analysis': result,
                'model': 'azure-cognitive'
            }
            
        except requests.RequestException as e:
            logger.error(f"Azure API error: {e}")
            return None
    
    def get_patient_ehr_data(self, patient_id: str) -> Optional[Dict]:
        """Get patient data from Epic EHR system"""
        if not all([self.config.EPIC_CLIENT_ID, self.config.EPIC_CLIENT_SECRET, self.config.EPIC_BASE_URL]):
            logger.warning("Epic EHR credentials not configured")
            return None
        
        try:
            # First, get access token
            token_url = f"{self.config.EPIC_BASE_URL}/oauth2/token"
            token_data = {
                'grant_type': 'client_credentials',
                'client_id': self.config.EPIC_CLIENT_ID,
                'client_secret': self.config.EPIC_CLIENT_SECRET
            }
            
            token_response = self.session.post(token_url, data=token_data, timeout=10)
            token_response.raise_for_status()
            token = token_response.json()['access_token']
            
            # Get patient data
            patient_url = f"{self.config.EPIC_BASE_URL}/api/FHIR/R4/Patient/{patient_id}"
            headers = {'Authorization': f'Bearer {token}'}
            
            patient_response = self.session.get(patient_url, headers=headers, timeout=10)
            patient_response.raise_for_status()
            
            return patient_response.json()
            
        except requests.RequestException as e:
            logger.error(f"Epic EHR API error: {e}")
            return None
    
    def get_fhir_patient_data(self, patient_id: str) -> Optional[Dict]:
        """Get patient data from FHIR-compliant server"""
        if not self.config.FHIR_BASE_URL:
            logger.warning("FHIR server URL not configured")
            return None
        
        try:
            url = f"{self.config.FHIR_BASE_URL}/Patient/{patient_id}"
            headers = {}
            
            if self.config.FHIR_API_KEY:
                headers['Authorization'] = f'Bearer {self.config.FHIR_API_KEY}'
            
            response = self.session.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            return response.json()
            
        except requests.RequestException as e:
            logger.error(f"FHIR API error: {e}")
            return None
    
    def enhance_avatar_3d(self, avatar_data: Dict) -> Optional[Dict]:
        """Enhance 3D avatar using external services"""
        if not self.config.REALITY_CAPTURE_API_KEY:
            logger.warning("3D enhancement API key not configured")
            return None
        
        try:
            # This is a placeholder for 3D enhancement API
            # You would integrate with services like RealityCapture, Agisoft, etc.
            url = "https://api.realitycapture.com/v1/enhance"
            headers = {
                'Authorization': f'Bearer {self.config.REALITY_CAPTURE_API_KEY}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                'avatar_data': avatar_data,
                'enhancement_type': 'medical_visualization'
            }
            
            response = self.session.post(url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            
            return response.json()
            
        except requests.RequestException as e:
            logger.error(f"3D enhancement API error: {e}")
            return None

# Global API service instance
api_service = APIService() 