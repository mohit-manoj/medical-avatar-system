from typing import Dict, List, Optional
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

class OpenRouterWrapper:
    """Enhanced OpenRouter API integration with multiple specialized models"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENROUTER_API_KEY')
        self.base_url = "https://openrouter.ai/api/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/",  # Required by OpenRouter
            "X-Title": "Medical Avatar System"  # Application name
        }
        
        # Define model configurations for different tasks using free models
        self.models = {
            'medical_analysis': {
                'model': 'google/gemini-pro',  # Powerful free model for medical analysis
                'temperature': 0.3,
                'max_tokens': 1000,
                'frequency_penalty': 0,
                'presence_penalty': 0
            },
            'symptom_analysis': {
                'model': 'google/gemini-2.5-flash',  # Fast and efficient for symptom analysis
                'temperature': 0.2,
                'max_tokens': 800,
                'frequency_penalty': 0,
                'presence_penalty': 0
            },
            'medicine_effects': {
                'model': 'google/gemini-2.5-flash',  # Quick for real-time simulations
                'temperature': 0.4,
                'max_tokens': 500,
                'frequency_penalty': 0,
                'presence_penalty': 0
            },
            'visualization': {
                'model': 'google/gemini-pro',  # Better for detailed visualization tasks
                'temperature': 0.2,
                'max_tokens': 600,
                'frequency_penalty': 0,
                'presence_penalty': 0
            },
            'emergency': {
                'model': 'anthropic/claude-2',  # Changed from GPT-4 for better compatibility
                'temperature': 0.1,
                'max_tokens': 1000,
                'frequency_penalty': 0,
                'presence_penalty': 0
            }
        }
    
    def _call_api(self, model_type: str, prompt: str, system_message: str) -> Dict:
        """Make an API call to OpenRouter"""
        if not self.api_key:
            raise ValueError("OpenRouter API key not configured")
        
        model_config = self.models[model_type]
        endpoint = f"{self.base_url}/chat/completions"
        
        payload = {
            "model": model_config['model'],
            "temperature": model_config['temperature'],
            "max_tokens": model_config['max_tokens'],
            "frequency_penalty": model_config['frequency_penalty'],
            "presence_penalty": model_config['presence_penalty'],
            "stream": False,
            "messages": [
                {
                    "role": "system",
                    "content": system_message
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
        
        try:
            response = requests.post(endpoint, headers=self.headers, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error calling OpenRouter API: {str(e)}")
    
    def analyze_medical_text(self, text: str) -> Dict:
        """Analyze medical text using medical analysis model"""
        system_message = """You are a specialized medical analysis system. 
        Analyze the medical text and extract:
        - Primary conditions and diagnoses
        - Symptoms and their severity
        - Recommended treatments
        - Potential complications
        - Risk factors
        Format the response as structured JSON."""
        
        return self._call_api('medical_analysis', text, system_message)
    
    def analyze_symptoms(self, patient_data: Dict) -> Dict:
        """Analyze symptoms using symptom analysis model"""
        symptoms_list = ', '.join(patient_data.get('symptoms', []))
        prompt = f"""
        Analyze these symptoms in detail:
        Symptoms: {symptoms_list}
        Severity: {patient_data.get('severity', 'N/A')}
        Duration: {patient_data.get('duration', 'N/A')}
        
        Provide:
        1. Symptom correlations
        2. Potential underlying causes
        3. Progression indicators
        4. Risk assessment
        5. Visual manifestation details"""
        
        system_message = "You are a medical symptom analysis expert. Provide detailed symptom analysis with visual correlation data."
        
        return self._call_api('symptom_analysis', prompt, system_message)
    
    def generate_avatar_state(self, medical_data: Dict) -> Dict:
        """Generate avatar state using visualization model"""
        prompt = f"""
        Generate a detailed 3D avatar visualization state for these medical conditions:
        
        PATIENT CONDITIONS:
        - Primary Diagnosis: {medical_data.get('diagnosis', 'N/A')}
        - Symptoms: {', '.join(medical_data.get('symptoms', []))}
        - Severity Level: {medical_data.get('severity', 'N/A')}
        - Affected Areas: {medical_data.get('affected_areas', [])}
        
        REQUIRED VISUALIZATION ELEMENTS:
        1. Body posture and stance
        2. Skin color and texture changes
        3. Visible symptoms representation
        4. Anatomical highlight areas
        5. Movement restrictions
        6. Pain point indicators
        7. Severity visual indicators
        
        Return JSON with precise 3D visualization parameters."""
        
        system_message = "You are a medical visualization expert. Generate detailed 3D avatar states based on medical conditions."
        
        return self._call_api('visualization', prompt, system_message)
    
    def check_critical_interaction(self, medicine_data: Dict, patient_data: Dict) -> Dict:
        """Check for critical medicine interactions using emergency model"""
        prompt = f"""
        URGENT MEDICAL INTERACTION CHECK:
        
        Medicine Details:
        - Name: {medicine_data.get('name')}
        - Active Ingredients: {medicine_data.get('active_ingredients')}
        - Dosage: {medicine_data.get('dosage')}
        
        Patient Condition:
        - Current Diagnosis: {patient_data.get('diagnosis')}
        - Active Symptoms: {', '.join(patient_data.get('symptoms', []))}
        - Severity: {patient_data.get('severity')}
        - Known Allergies: {patient_data.get('allergies', [])}
        - Current Medications: {patient_data.get('current_medications', [])}
        
        Perform urgent safety check and return:
        1. Interaction warnings
        2. Contraindications
        3. Risk level assessment
        4. Emergency precautions
        5. Monitoring requirements"""
        
        system_message = "You are an emergency medical interaction verification system. Identify critical safety issues and interactions."
        
        return self._call_api('emergency', prompt, system_message)
    
    def simulate_medicine_effects(self, medicine_data: Dict, patient_data: Dict) -> Dict:
        """Simulate medicine effects using medicine effects model"""
        prompt = f"""
        Simulate detailed medicine effects:
        
        MEDICINE:
        Name: {medicine_data.get('name')}
        Active Ingredients: {medicine_data.get('active_ingredients')}
        Dosage: {medicine_data.get('dosage')}
        Administration: {medicine_data.get('administration')}
        
        PATIENT:
        Current Conditions: {patient_data.get('diagnosis')}
        Current Symptoms: {', '.join(patient_data.get('symptoms', []))}
        Severity: {patient_data.get('severity')}
        
        Provide detailed changes in:
        1. Symptom progression
        2. Visual indicators
        3. Expected timeline
        4. Side effects
        5. Monitoring points"""
        
        system_message = "You are a medical simulation expert. Provide detailed analysis of medicine effects on patient conditions."
        
        return self._call_api('medicine_effects', prompt, system_message)
