import unittest
from dotenv import load_dotenv
import os
from ai_wrapper import OpenRouterWrapper
from avatar_engine_ai import AvatarEngineAI

load_dotenv()

class TestAIIntegration(unittest.TestCase):
    def setUp(self):
        self.ai_wrapper = OpenRouterWrapper()
        self.avatar_engine = AvatarEngineAI()
        
    def test_openrouter_api_key(self):
        """Test if OpenRouter API key is configured"""
        self.assertIsNotNone(os.getenv('OPENROUTER_API_KEY'), 
                           "OpenRouter API key not found in .env file")
    
    def test_medical_text_analysis(self):
        """Test medical text analysis"""
        test_text = "Patient presents with high blood pressure (150/95), " \
                   "frequent headaches, and dizziness. History of hypertension."
        
        try:
            result = self.ai_wrapper.analyze_medical_text(test_text)
            self.assertIsNotNone(result)
            self.assertIn('choices', result)
        except Exception as e:
            self.fail(f"Medical text analysis failed: {str(e)}")
    
    def test_avatar_state_generation(self):
        """Test avatar state generation"""
        medical_data = {
            "diagnosis": "hypertension",
            "symptoms": ["high blood pressure", "headache", "dizziness"],
            "severity": "moderate"
        }
        
        try:
            result = self.avatar_engine.update_avatar_state(medical_data)
            self.assertIsNotNone(result)
            self.assertIsInstance(result, dict)
            self.assertIn('posture', result)
            self.assertIn('expression', result)
        except Exception as e:
            self.fail(f"Avatar state generation failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()
