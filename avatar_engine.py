import json
from typing import List, Dict, Any

class AvatarEngine:
    def __init__(self):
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
    
    def generate_avatar_state(self, medical_reports: List) -> Dict[str, Any]:
        """Generate avatar visualization state based on medical reports"""
        avatar_state = {
            'conditions': [],
            'affected_areas': {},
            'overall_health': 100,
            'symptoms': [],
            'visual_effects': []
        }
        
        total_severity = 0
        condition_count = 0
        
        for report in medical_reports:
            # Handle both SQLAlchemy objects and dictionaries
            if hasattr(report, 'diagnosis'):
                # SQLAlchemy object
                diagnosis = report.diagnosis.lower()
                severity = report.severity.lower()
                symptoms = report.get_symptoms_list()
            else:
                # Dictionary object
                diagnosis = report.get('diagnosis', '').lower()
                severity = report.get('severity', 'mild').lower()
                symptoms = report.get('symptoms', [])
            
            # Map diagnosis to avatar visualization
            for condition, mapping in self.condition_mappings.items():
                if condition in diagnosis:
                    severity_multiplier = self.severity_multipliers.get(severity, 0.5)
                    intensity = mapping['intensity'] * severity_multiplier
                    
                    avatar_state['conditions'].append({
                        'name': condition,
                        'severity': severity,
                        'area': mapping['area'],
                        'color': mapping['color'],
                        'intensity': intensity,
                        'symptoms': symptoms
                    })
                    
                    # Track affected areas
                    area = mapping['area']
                    if area not in avatar_state['affected_areas']:
                        avatar_state['affected_areas'][area] = []
                    
                    avatar_state['affected_areas'][area].append({
                        'condition': condition,
                        'intensity': intensity,
                        'color': mapping['color']
                    })
                    
                    total_severity += intensity
                    condition_count += 1
                    avatar_state['symptoms'].extend(symptoms)
        
        # Calculate overall health score
        if condition_count > 0:
            average_severity = total_severity / condition_count
            avatar_state['overall_health'] = max(0, 100 - (average_severity * 100))
        
        # Remove duplicate symptoms
        avatar_state['symptoms'] = list(set(avatar_state['symptoms']))
        
        # Generate visual effects for avatar
        avatar_state['visual_effects'] = self._generate_visual_effects(avatar_state)
        
        return avatar_state
    
    def _generate_visual_effects(self, avatar_state: Dict) -> List[Dict]:
        """Generate visual effects for 3D avatar based on conditions"""
        effects = []
        
        for area, conditions in avatar_state['affected_areas'].items():
            if not conditions:
                continue
                
            # Calculate combined intensity for this area
            total_intensity = sum(c['intensity'] for c in conditions)
            dominant_color = max(conditions, key=lambda x: x['intensity'])['color']
            
            effects.append({
                'area': area,
                'type': 'highlight',
                'color': dominant_color,
                'intensity': min(1.0, total_intensity),
                'animation': 'pulse' if total_intensity > 0.7 else 'glow'
            })
        
        return effects
    
    def simulate_medicine_interaction(self, current_state: Dict, medicine_effects: Dict) -> Dict:
        """Simulate how medicine affects the current avatar state"""
        new_state = current_state.copy()
        
        # Apply positive effects
        for effect in medicine_effects.get('positive_effects', []):
            self._apply_medicine_effect(new_state, effect, positive=True)
        
        # Apply side effects
        for effect in medicine_effects.get('side_effects', []):
            self._apply_medicine_effect(new_state, effect, positive=False)
        
        # Recalculate overall health
        if new_state['conditions']:
            total_severity = sum(c['intensity'] for c in new_state['conditions'])
            average_severity = total_severity / len(new_state['conditions'])
            new_state['overall_health'] = max(0, 100 - (average_severity * 100))
        
        return new_state
    
    def _apply_medicine_effect(self, state: Dict, effect: Dict, positive: bool = True):
        """Apply a specific medicine effect to avatar state"""
        effect_type = effect.get('type')
        intensity = effect.get('intensity', 0.1)
        
        if positive:
            # Reduce existing condition intensities
            for condition in state['conditions']:
                if effect_type in condition['name'].lower():
                    condition['intensity'] = max(0, condition['intensity'] - intensity)
        else:
            # Add new side effect as temporary condition
            state['conditions'].append({
                'name': effect_type,
                'severity': 'mild',
                'area': effect.get('area', 'general'),
                'color': '#ffaa00',
                'intensity': intensity,
                'symptoms': [effect_type],
                'temporary': True
            })
