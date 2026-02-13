from typing import List, Dict, Optional

class TrendService:
    """Service for analyzing trends between reports"""
    
    @staticmethod
    def compare_reports(current_report: Dict, previous_report: Dict) -> Dict:
        """Compare two reports and generate insights"""
        comparisons = []
        insights = []
        
        current_params = {p["parameter"]: p for p in current_report.get("parameters", [])}
        previous_params = {p["parameter"]: p for p in previous_report.get("parameters", [])}
        
        # Compare common parameters
        for param_name in current_params.keys():
            if param_name in previous_params:
                try:
                    current_val = float(current_params[param_name]["value"])
                    previous_val = float(previous_params[param_name]["value"])
                    
                    change = current_val - previous_val
                    change_percent = (change / previous_val * 100) if previous_val != 0 else 0
                    
                    comparison = {
                        "parameter": param_name,
                        "previous_value": f"{previous_val} {previous_params[param_name].get('unit', '')}".strip(),
                        "current_value": f"{current_val} {current_params[param_name].get('unit', '')}".strip(),
                        "change": f"{'+' if change > 0 else ''}{change:.1f} ({change_percent:+.1f}%)",
                        "insight": TrendService._generate_insight(param_name, change, change_percent)
                    }
                    comparisons.append(comparison)
                    
                    # Generate specific insights
                    if abs(change_percent) > 10:
                        if change > 0:
                            insights.append(f"{param_name} increased by {abs(change_percent):.1f}%")
                        else:
                            insights.append(f"{param_name} decreased by {abs(change_percent):.1f}%")
                
                except ValueError:
                    continue
        
        return {
            "comparison": comparisons,
            "insights": insights
        }
    
    @staticmethod
    def _generate_insight(parameter: str, change: float, change_percent: float) -> str:
        """Generate insight text for parameter change"""
        param_lower = parameter.lower()
        
        if abs(change_percent) < 5:
            return "Stable"
        
        if change > 0:
            direction = "increased"
            status = "worsening" if param_lower in ["glucose", "cholesterol", "hba1c"] else "improving"
        else:
            direction = "decreased"
            status = "improving" if param_lower in ["glucose", "cholesterol", "hba1c"] else "worsening"
        
        if abs(change_percent) > 20:
            magnitude = "significantly"
        elif abs(change_percent) > 10:
            magnitude = "moderately"
        else:
            magnitude = "slightly"
        
        return f"{magnitude.capitalize()} {direction} - {status}"
