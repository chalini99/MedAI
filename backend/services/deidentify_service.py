import re

class DeidentifyService:
    """Service for removing PII from medical reports"""
    
    @staticmethod
    def deidentify_text(text: str) -> str:
        """Remove names, phone numbers, and hospital IDs"""
        
        # Remove phone numbers (various formats)
        text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE]', text)
        text = re.sub(r'\b\d{10}\b', '[PHONE]', text)
        
        # Remove hospital/patient IDs (alphanumeric patterns)
        text = re.sub(r'\b[A-Z]{2,}\d{4,}\b', '[ID]', text)
        text = re.sub(r'\bID:\s*\w+\b', 'ID: [REDACTED]', text, flags=re.IGNORECASE)
        text = re.sub(r'\bPatient ID:\s*\w+\b', 'Patient ID: [REDACTED]', text, flags=re.IGNORECASE)
        
        # Remove email addresses
        text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL]', text)
        
        # Remove common name patterns (Mr., Mrs., Dr. followed by capitalized words)
        text = re.sub(r'\b(Mr\.|Mrs\.|Ms\.|Dr\.)\s+[A-Z][a-z]+(\s+[A-Z][a-z]+)*\b', r'\1 [NAME]', text)
        
        # Remove dates of birth
        text = re.sub(r'\b(DOB|Date of Birth):\s*\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', r'\1: [REDACTED]', text, flags=re.IGNORECASE)
        
        return text
