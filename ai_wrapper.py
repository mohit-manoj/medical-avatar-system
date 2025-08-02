from typing import Dict, List, Optional
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

class OpenRouterWrapper:
    """Wrapper for OpenRouter API integration with multiple models"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENROUTER_API_KEY')
        self.base_url = "https://openrouter.ai/api/v1"
        
        # Define model configurations for different tasks
        self.models = {
            'medical_analysis': {
                'model': 'anthropic/claude-2',  # Best for medical text analysis
                'temperature': 0.3,
                'max_tokens': 1000
            },
            'symptom_analysis': {
                'model': 'google/palm-2',  # Good for structured data analysis
                'temperature': 0.2,
                'max_tokens': 800
            },
            'medicine_effects': {
                'model': 'anthropic/claude-instant-1',  # Fast for real-time simulations
                'temperature': 0.4,
                'max_tokens': 500
            },
            'visualization': {
                'model': 'meta-llama/codellama-34b',  # Good for generating visualization data
                'temperature': 0.2,
                'max_tokens': 600
            },
            'emergency': {
                'model': 'openai/gpt-4',  # Most capable for critical situations
                'temperature': 0.1,
                'max_tokens': 1000
            }
        }
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def analyze_medical_text(self, text: str) -> Dict:
        """Analyze medical text using OpenRouter API with specialized models"""
        if not self.api_key:
            raise ValueError("OpenRouter API key not configured")
        
        endpoint = f"{self.base_url}/chat/completions"
        model_config = self.models['medical_analysis']
        
        payload = {
            "model": model_config['model'],
            "temperature": model_config['temperature'],
            "max_tokens": model_config['max_tokens'],
            "messages": [
                {
                    "role": "system",
                    "content": """You are a specialized medical analysis system. Analyze the medical text and extract:
                    - Primary conditions and diagnoses
                    - Symptoms and their severity
                    - Recommended treatments
                    - Potential complications
                    - Risk factors
                    Format the response as structured JSON."""
                },
                {
                    "role": "user",
                    "content": text
                }
            ]
        }
        
        try:
            response = requests.post(endpoint, headers=self.headers, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error calling OpenRouter API: {str(e)}")
    
    def generate_avatar_state(self, medical_data: Dict) -> Dict:
        """Generate avatar state based on medical data using visualization model"""
        if not self.api_key:
            raise ValueError("OpenRouter API key not configured")
        
        endpoint = f"{self.base_url}/chat/completions"
        model_config = self.models['visualization']
        
        # Enhanced medical data prompt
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
        
        Return JSON with precise 3D visualization parameters.
        """
        
        payload = {
            "model": model_config['model'],
            "temperature": model_config['temperature'],
            "max_tokens": model_config['max_tokens'],
            "messages": [
                {
                    "role": "system",
                    "content": "You are a medical visualization expert. Generate detailed avatar states based on medical conditions."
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

    def simulate_medicine_effects(self, medicine_data: Dict, patient_data: Dict) -> Dict:
        """Simulate medicine effects on patient's avatar"""
        if not self.api_key:
            raise ValueError("OpenRouter API key not configured")
        
        endpoint = f"{self.base_url}/chat/completions"
        
        prompt = f"""
        Simulate the effects of medicine:
        - Medicine: {medicine_data.get('name')}
        - Active Ingredients: {medicine_data.get('active_ingredients')}
        
        On patient with conditions:
        - Current Diagnosis: {patient_data.get('diagnosis')}
        - Current Symptoms: {', '.join(patient_data.get('symptoms', []))}
        - Severity: {patient_data.get('severity')}
        
        Provide detailed changes in avatar state.
        """
        
        payload = {
            "model": "anthropic/claude-2",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a medical simulation expert. Simulate and visualize medicine effects on patients."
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
