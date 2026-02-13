from typing import Dict, List

class SummarizationService:
    """Service for generating technical and patient-friendly summaries"""
    
    @staticmethod
    def generate_technical_summary(parameters: List[Dict], abnormalities: List[Dict]) -> str:
        """Generate technical summary for healthcare professionals"""
        if not parameters:
            return "No parameters extracted from the report."
        
        summary_parts = []
        
        # Count parameters
        summary_parts.append(f"Report contains {len(parameters)} parameters.")
        
        # Abnormalities
        if abnormalities:
            high_severity = [a for a in abnormalities if a["severity"] == "High"]
            moderate_severity = [a for a in abnormalities if a["severity"] == "Moderate"]
            
            if high_severity:
                params = ", ".join([a["parameter"] for a in high_severity])
                summary_parts.append(f"Critical findings: {params}.")
            
            if moderate_severity:
                params = ", ".join([a["parameter"] for a in moderate_severity])
                summary_parts.append(f"Moderate abnormalities: {params}.")
        else:
            summary_parts.append("All parameters within normal ranges.")
        
        return " ".join(summary_parts)
    
    @staticmethod
    def generate_patient_summary(parameters: List[Dict], abnormalities: List[Dict]) -> str:
        """Generate patient-friendly summary"""
        if not parameters:
            return "We couldn't find any test results in your report."
        
        summary_parts = []
        
        if not abnormalities:
            summary_parts.append("Good news! All your test results are within normal ranges.")
        else:
            high_severity = [a for a in abnormalities if a["severity"] == "High"]
            moderate_severity = [a for a in abnormalities if a["severity"] == "Moderate"]
            
            if high_severity:
                summary_parts.append(
                    f"Your report shows some values that need attention: "
                    f"{', '.join([a['parameter'] for a in high_severity])}. "
                    f"Please consult your doctor about these findings."
                )
            
            if moderate_severity:
                summary_parts.append(
                    f"Some values are slightly outside normal range: "
                    f"{', '.join([a['parameter'] for a in moderate_severity])}. "
                    f"Your doctor may want to monitor these."
                )
            
            low_severity = [a for a in abnormalities if a["severity"] == "Low"]
            if low_severity and not high_severity and not moderate_severity:
                summary_parts.append(
                    f"Most values are good, with minor variations in: "
                    f"{', '.join([a['parameter'] for a in low_severity])}."
                )
        
        return " ".join(summary_parts)
    
    @staticmethod
    def generate_summaries(parameters: List[Dict], abnormalities: List[Dict]) -> Dict[str, str]:
        """Generate both technical and patient summaries"""
        return {
            "technical_summary": SummarizationService.generate_technical_summary(parameters, abnormalities),
            "patient_summary": SummarizationService.generate_patient_summary(parameters, abnormalities)
        }
