from typing import Dict, List, Any
from ai_wrapper import OpenRouterWrapper
from models import db, AvatarState

class AvatarEngineAI:
    """Enhanced Avatar Engine with AI integration for medical simulations"""
    
    def __init__(self):
        self.ai_wrapper = OpenRouterWrapper()
        self.condition_mappings = {
            'hypertension': {'area': 'cardiovascular', 'color': '#ff4444', 'intensity': 0.7},
            'diabetes': {'area': 'endocrine', 'color': '#ffaa44', 'intensity': 0.6},
            'asthma': {'area': 'respiratory', 'color': '#44aaff', 'intensity': 0.5},
            'arthritis': {'area': 'musculoskeletal', 'color': '#ff8844', 'intensity': 0.6},
            'depression': {'area': 'neurological', 'color': '#8844ff', 'intensity': 0.4},
            'migraine': {'area': 'neurological', 'color': '#ff44aa', 'intensity': 0.8},
            'fever': {'area': 'general', 'color': '#ff6644', 'intensity': 0.9},
            'fatigue': {'area': 'general', 'color': '#ffcc44', 'intensity': 0.5}
        }
        
        self.severity_multipliers = {
            'mild': 0.3,
            'moderate': 0.6,
            'severe': 1.0
        }
        
        self.current_state = self.get_default_state()
    
    def get_default_state(self) -> Dict[str, Any]:
        """Get default avatar state"""
        return {
            'conditions': [],
            'affected_areas': {},
            'overall_health': 100,
            'symptoms': [],
            'visual_effects': [],
            'posture': 'normal',
            'skin_color': 'normal',
            'expression': 'neutral',
            'movement': 'normal',
            'highlighted_areas': []
        }
    
    def update_avatar_state(self, medical_data: Dict) -> Dict[str, Any]:
        """Update avatar state using both AI and rule-based systems"""
        try:
            # Get AI-generated state suggestions
            ai_response = self.ai_wrapper.generate_avatar_state(medical_data)
            
            if 'choices' in ai_response:
                ai_suggestions = ai_response['choices'][0]['message']['content']
                self._apply_ai_suggestions(ai_suggestions)
            
            # Apply rule-based updates
            self._apply_medical_data(medical_data)
            
            return self.current_state
        except Exception as e:
            print(f"Error updating avatar state: {str(e)}")
            return self.current_state
    
    def _apply_ai_suggestions(self, suggestions: str):
        """Apply AI-generated suggestions to avatar state"""
        try:
            if "posture" in suggestions.lower():
                self.current_state["posture"] = "affected"
            if "skin" in suggestions.lower():
                self.current_state["skin_color"] = "affected"
            if "pain" in suggestions.lower() or "discomfort" in suggestions.lower():
                self.current_state["expression"] = "pain"
            
            # Extract highlighted areas from suggestions
            areas = []
            if "head" in suggestions.lower():
                areas.append("head")
            if "chest" in suggestions.lower():
                areas.append("chest")
            if "joints" in suggestions.lower():
                areas.append("joints")
            
            self.current_state["highlighted_areas"] = areas
            
        except Exception as e:
            print(f"Error applying AI suggestions: {str(e)}")
    
    def _apply_medical_data(self, medical_data: Dict):
        """Apply medical data using rule-based system"""
        try:
            diagnosis = medical_data.get('diagnosis', '').lower()
            severity = medical_data.get('severity', 'moderate')
            symptoms = medical_data.get('symptoms', [])
            
            # Update conditions
            if diagnosis in self.condition_mappings:
                condition = self.condition_mappings[diagnosis]
                intensity = condition['intensity'] * self.severity_multipliers[severity]
                
                self.current_state['conditions'].append({
                    'name': diagnosis,
                    'area': condition['area'],
                    'intensity': intensity
                })
                
                # Update affected areas
                if condition['area'] not in self.current_state['affected_areas']:
                    self.current_state['affected_areas'][condition['area']] = {
                        'color': condition['color'],
                        'intensity': intensity
                    }
            
            # Update symptoms
            self.current_state['symptoms'].extend(symptoms)
            
            # Calculate overall health
            health_impact = len(symptoms) * self.severity_multipliers[severity] * 10
            self.current_state['overall_health'] = max(0, min(100, 100 - health_impact))
            
        except Exception as e:
            print(f"Error applying medical data: {str(e)}")
    
    def simulate_medicine_effects(self, medicine_data: Dict, patient_data: Dict) -> Dict[str, Any]:
        """Simulate medicine effects on avatar"""
        try:
            # Get AI simulation of medicine effects
            simulation = self.ai_wrapper.simulate_medicine_effects(medicine_data, patient_data)
            
            if 'choices' in simulation:
                effect_description = simulation['choices'][0]['message']['content']
                self._apply_medicine_effects(effect_description)
                
                # Save state to database
                avatar_state = AvatarState(
                    patient_id=patient_data.get('patient_id'),
                    state_data=self.current_state,
                    conditions=[c['name'] for c in self.current_state['conditions']],
                    affected_areas=self.current_state['affected_areas'],
                    symptoms=self.current_state['symptoms'],
                    visual_effects=self.current_state['visual_effects'],
                    overall_health=self.current_state['overall_health']
                )
                db.session.add(avatar_state)
                db.session.commit()
            
            return self.current_state
        except Exception as e:
            print(f"Error simulating medicine effects: {str(e)}")
            return self.current_state
    
    def _apply_medicine_effects(self, effect_description: str):
        """Apply medicine effects to avatar state"""
        if "improve" in effect_description.lower() or "reduce" in effect_description.lower():
            self.current_state["expression"] = "improving"
        
        if "normalize" in effect_description.lower():
            self.current_state["posture"] = "normal"
            self.current_state["skin_color"] = "normal"
        
        # Update affected areas based on effects
        affected_areas = self.current_state["highlighted_areas"]
        if "pain relief" in effect_description.lower():
            affected_areas = [area for area in affected_areas 
                            if "pain" not in effect_description.lower() or area not in effect_description.lower()]
        
        self.current_state["highlighted_areas"] = affected_areas
        
        # Improve overall health based on positive effects
        if "improve" in effect_description.lower():
            self.current_state["overall_health"] = min(100, self.current_state["overall_health"] + 10)
