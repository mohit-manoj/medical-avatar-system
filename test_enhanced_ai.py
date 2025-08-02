import unittest
from dotenv import load_dotenv
import os
from ai_wrapper_new import OpenRouterWrapper

load_dotenv()

class TestEnhancedAIIntegration(unittest.TestCase):
    def setUp(self):
        self.ai = OpenRouterWrapper()
        self.sample_patient = {
            "diagnosis": "hypertension",
            "symptoms": ["high blood pressure", "headache", "dizziness"],
            "severity": "moderate",
            "duration": "2 weeks",
            "allergies": ["penicillin"],
            "current_medications": ["lisinopril"]
        }
        self.sample_medicine = {
            "name": "Amlodipine",
            "active_ingredients": ["amlodipine besylate"],
            "dosage": "5mg",
            "administration": "oral",
            "critical": True
        }
    
    def test_openrouter_api_key(self):
        """Test if OpenRouter API key is configured"""
        self.assertIsNotNone(os.getenv('OPENROUTER_API_KEY'), 
                           "OpenRouter API key not found in .env file")
    
    def test_medical_text_analysis(self):
        """Test medical text analysis with Claude-2"""
        test_text = """
        Patient presents with blood pressure of 150/95 mmHg, 
        frequent headaches, and occasional dizziness. 
        History of hypertension in family. No other significant 
        medical history. Currently not on any medication.
        """
        
        try:
            result = self.ai.analyze_medical_text(test_text)
            self.assertIsNotNone(result)
            self.assertIn('choices', result)
        except Exception as e:
            self.fail(f"Medical text analysis failed: {str(e)}")
    
    def test_symptom_analysis(self):
        """Test symptom analysis with PaLM2"""
        try:
            result = self.ai.analyze_symptoms(self.sample_patient)
            self.assertIsNotNone(result)
            self.assertIn('choices', result)
        except Exception as e:
            self.fail(f"Symptom analysis failed: {str(e)}")
    
    def test_avatar_state_generation(self):
        """Test avatar state generation with CodeLLama"""
        try:
            result = self.ai.generate_avatar_state(self.sample_patient)
            self.assertIsNotNone(result)
            self.assertIn('choices', result)
        except Exception as e:
            self.fail(f"Avatar state generation failed: {str(e)}")
    
    def test_critical_interaction(self):
        """Test critical interaction check with GPT-4"""
        try:
            result = self.ai.check_critical_interaction(
                self.sample_medicine, self.sample_patient)
            self.assertIsNotNone(result)
            self.assertIn('choices', result)
        except Exception as e:
            self.fail(f"Critical interaction check failed: {str(e)}")
    
    def test_medicine_simulation(self):
        """Test medicine effect simulation with Claude Instant"""
        try:
            result = self.ai.simulate_medicine_effects(
                self.sample_medicine, self.sample_patient)
            self.assertIsNotNone(result)
            self.assertIn('choices', result)
        except Exception as e:
            self.fail(f"Medicine simulation failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()
