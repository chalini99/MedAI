from typing import List, Dict
import random

class XAIService:
    """Service for Explainable AI - providing evidence and confidence scores"""
    
    @staticmethod
    def generate_explanation(
        abnormalities: List[Dict],
        raw_text: str,
        parameters: List[Dict]
    ) -> Dict:
        """Generate XAI explanation with evidence"""
        
        highlighted_parameters = []
        evidence_snippets = []
        
        # Highlight abnormal parameters
        for abnormality in abnormalities:
            highlighted_parameters.append(abnormality["parameter"])
            
            # Extract evidence snippet from raw text
            param_name = abnormality["parameter"]
            param_value = abnormality["value"]
            
            # Find context around the parameter in text
            import re
            pattern = re.compile(f"{param_name}[:\s]+{param_value.split()[0]}", re.IGNORECASE)
            match = pattern.search(raw_text)
            
            if match:
                start = max(0, match.start() - 50)
                end = min(len(raw_text), match.end() + 50)
                snippet = raw_text[start:end].strip()
                evidence_snippets.append(f"...{snippet}...")
            else:
                evidence_snippets.append(
                    f"{param_name}: {param_value} - "
                    f"Severity: {abnormality['severity']}"
                )
        
        # Calculate confidence score based on data quality
        confidence_factors = []
        
        # Factor 1: Number of parameters extracted
        if len(parameters) > 5:
            confidence_factors.append(0.9)
        elif len(parameters) > 2:
            confidence_factors.append(0.7)
        else:
            confidence_factors.append(0.5)
        
        # Factor 2: Presence of reference ranges
        params_with_ranges = sum(1 for p in parameters if p.get("reference_range"))
        if params_with_ranges > 0:
            range_confidence = min(0.9, params_with_ranges / len(parameters))
            confidence_factors.append(range_confidence)
        else:
            confidence_factors.append(0.6)
        
        # Factor 3: Text quality (length and structure)
        if len(raw_text) > 500:
            confidence_factors.append(0.85)
        elif len(raw_text) > 200:
            confidence_factors.append(0.7)
        else:
            confidence_factors.append(0.5)
        
        # Calculate overall confidence
        confidence_score = sum(confidence_factors) / len(confidence_factors)
        
        return {
            "highlighted_parameters": highlighted_parameters,
            "evidence_snippets": evidence_snippets[:5],  # Limit to 5 snippets
            "confidence_score": round(confidence_score, 2)
        }
