from typing import Dict

class SimplificationService:
    """Service for converting medical terms to simple explanations"""
    
    MEDICAL_TERMS = {
        # Conditions
        "hyperglycemia": "High blood sugar",
        "hypoglycemia": "Low blood sugar",
        "anemia": "Low red blood cells or hemoglobin",
        "neutrophilia": "Increased infection-fighting white blood cells",
        "leukocytosis": "High white blood cell count",
        "thrombocytopenia": "Low platelet count",
        "hypertension": "High blood pressure",
        "hypotension": "Low blood pressure",
        "hyperlipidemia": "High cholesterol or fats in blood",
        
        # Parameters
        "hemoglobin": "Protein in red blood cells that carries oxygen",
        "hba1c": "Average blood sugar over 2-3 months",
        "glucose": "Blood sugar level",
        "cholesterol": "Fat-like substance in blood",
        "hdl": "Good cholesterol",
        "ldl": "Bad cholesterol",
        "triglycerides": "Type of fat in blood",
        "wbc": "White blood cells (fight infection)",
        "rbc": "Red blood cells (carry oxygen)",
        "platelets": "Blood cells that help clotting",
        "creatinine": "Waste product filtered by kidneys",
        "bun": "Blood urea nitrogen (kidney function marker)",
        
        # Units
        "mg/dl": "milligrams per deciliter",
        "g/dl": "grams per deciliter",
        "mmol/l": "millimoles per liter",
    }
    
    @staticmethod
    def simplify_term(term: str) -> str:
        """Convert medical term to simple explanation"""
        term_lower = term.lower().strip()
        return SimplificationService.MEDICAL_TERMS.get(term_lower, term)
    
    @staticmethod
    def simplify_text(text: str) -> str:
        """Simplify medical terms in text"""
        simplified = text
        for medical_term, simple_term in SimplificationService.MEDICAL_TERMS.items():
            # Case-insensitive replacement
            import re
            pattern = re.compile(re.escape(medical_term), re.IGNORECASE)
            simplified = pattern.sub(f"{simple_term} ({medical_term})", simplified)
        return simplified
    
    @staticmethod
    def get_parameter_explanation(parameter: str) -> str:
        """Get explanation for a specific parameter"""
        explanation = SimplificationService.simplify_term(parameter)
        if explanation == parameter:
            return f"{parameter} is a medical test parameter"
        return explanation
