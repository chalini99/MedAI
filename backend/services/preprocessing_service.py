import re
from typing import List, Dict

class PreprocessingService:
    """Service for text preprocessing and parameter extraction"""
    
    @staticmethod
    def normalize_text(text: str) -> str:
        """Normalize units and clean text"""
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text)
        
        # Normalize units
        text = re.sub(r'\bmg/dl\b', 'mg/dL', text, flags=re.IGNORECASE)
        text = re.sub(r'\bg/dl\b', 'g/dL', text, flags=re.IGNORECASE)
        text = re.sub(r'\bmmol/l\b', 'mmol/L', text, flags=re.IGNORECASE)
        
        return text.strip()
    
    @staticmethod
    def extract_parameters(text: str) -> List[Dict[str, str]]:
        """Extract structured parameters using regex"""
        parameters = []
        
        # Pattern: Parameter: Value Unit (Reference: Range)
        pattern = r'([A-Za-z\s]+):\s*([\d.]+)\s*([a-zA-Z/]+)?\s*(?:\((?:Reference|Ref|Normal):\s*([\d.\-\s]+[a-zA-Z/]*)\))?'
        
        matches = re.finditer(pattern, text)
        for match in matches:
            param = {
                "parameter": match.group(1).strip(),
                "value": match.group(2).strip(),
                "unit": match.group(3).strip() if match.group(3) else "",
                "reference_range": match.group(4).strip() if match.group(4) else ""
            }
            parameters.append(param)
        
        # Common medical parameters patterns
        common_params = {
            r'Glucose[:\s]+(\d+\.?\d*)\s*(mg/dL)?': ('Glucose', 'mg/dL', '70-100'),
            r'Hemoglobin[:\s]+(\d+\.?\d*)\s*(g/dL)?': ('Hemoglobin', 'g/dL', '12-17'),
            r'HbA1c[:\s]+(\d+\.?\d*)\s*%?': ('HbA1c', '%', '4-5.6'),
            r'Cholesterol[:\s]+(\d+\.?\d*)\s*(mg/dL)?': ('Cholesterol', 'mg/dL', '<200'),
            r'WBC[:\s]+(\d+\.?\d*)\s*(cells/μL)?': ('WBC', 'cells/μL', '4000-11000'),
        }
        
        for pattern, (name, unit, ref_range) in common_params.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                parameters.append({
                    "parameter": name,
                    "value": match.group(1),
                    "unit": unit,
                    "reference_range": ref_range
                })
        
        return parameters
