from typing import List, Dict, Tuple
import re

class EntityExtractionService:
    """Service for medical entity extraction and abnormality detection"""
    
    # Reference ranges for common parameters
    REFERENCE_RANGES = {
        "glucose": (70, 100, "mg/dL"),
        "hemoglobin": (12, 17, "g/dL"),
        "hba1c": (4, 5.6, "%"),
        "cholesterol": (0, 200, "mg/dL"),
        "wbc": (4000, 11000, "cells/μL"),
        "rbc": (4.5, 5.5, "million cells/μL"),
        "platelets": (150000, 400000, "cells/μL"),
    }
    
    # Medical condition keywords
    CONDITION_KEYWORDS = {
        "anemia": ["anemia", "low hemoglobin", "low hb"],
        "hyperglycemia": ["hyperglycemia", "high glucose", "high blood sugar"],
        "hypoglycemia": ["hypoglycemia", "low glucose", "low blood sugar"],
        "neutrophilia": ["neutrophilia", "high neutrophils"],
        "leukocytosis": ["leukocytosis", "high wbc"],
        "thrombocytopenia": ["thrombocytopenia", "low platelets"],
    }
    
    @staticmethod
    def parse_reference_range(ref_range: str) -> Tuple[float, float]:
        """Parse reference range string"""
        try:
            if '-' in ref_range:
                parts = ref_range.split('-')
                low = float(re.sub(r'[^\d.]', '', parts[0]))
                high = float(re.sub(r'[^\d.]', '', parts[1]))
                return low, high
            elif '<' in ref_range:
                high = float(re.sub(r'[^\d.]', '', ref_range))
                return 0, high
            elif '>' in ref_range:
                low = float(re.sub(r'[^\d.]', '', ref_range))
                return low, float('inf')
        except:
            pass
        return None, None
    
    @staticmethod
    def detect_abnormality(parameter: str, value: float, ref_range: str = None) -> Tuple[bool, str]:
        """Detect if parameter is abnormal and assign severity"""
        param_lower = parameter.lower().replace(" ", "")
        
        # Get reference range
        low, high = None, None
        if ref_range:
            low, high = EntityExtractionService.parse_reference_range(ref_range)
        elif param_lower in EntityExtractionService.REFERENCE_RANGES:
            low, high, _ = EntityExtractionService.REFERENCE_RANGES[param_lower]
        
        if low is None or high is None:
            return False, "Low"
        
        # Check abnormality and severity
        if value < low:
            deviation = (low - value) / low
            if deviation > 0.3:
                return True, "High"
            elif deviation > 0.15:
                return True, "Moderate"
            else:
                return True, "Low"
        elif value > high:
            deviation = (value - high) / high
            if deviation > 0.3:
                return True, "High"
            elif deviation > 0.15:
                return True, "Moderate"
            else:
                return True, "Low"
        
        return False, "Low"
    
    @staticmethod
    def detect_conditions(text: str) -> List[str]:
        """Detect medical conditions from keywords"""
        detected = []
        text_lower = text.lower()
        
        for condition, keywords in EntityExtractionService.CONDITION_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text_lower:
                    detected.append(condition)
                    break
        
        return detected
    
    @staticmethod
    def extract_entities(parameters: List[Dict], raw_text: str) -> Dict:
        """Extract medical entities and abnormalities"""
        abnormalities = []
        severity_scores = []
        
        for param in parameters:
            try:
                value = float(param["value"])
                is_abnormal, severity = EntityExtractionService.detect_abnormality(
                    param["parameter"],
                    value,
                    param.get("reference_range")
                )
                
                if is_abnormal:
                    severity_score = {"Low": 1, "Moderate": 2, "High": 3}[severity]
                    severity_scores.append(severity_score)
                    
                    abnormalities.append({
                        "parameter": param["parameter"],
                        "value": f"{param['value']} {param.get('unit', '')}".strip(),
                        "severity": severity,
                        "description": f"{param['parameter']} is {'elevated' if value > 0 else 'low'}"
                    })
            except ValueError:
                continue
        
        # Detect conditions
        conditions = EntityExtractionService.detect_conditions(raw_text)
        
        # Calculate overall severity score
        avg_severity = sum(severity_scores) / len(severity_scores) if severity_scores else 0
        
        return {
            "parameters": parameters,
            "abnormalities": abnormalities,
            "conditions": conditions,
            "severity_score": round(avg_severity, 2)
        }
