from typing import List, Dict

class RecommendationService:
    """Service for generating health recommendations"""
    
    RECOMMENDATIONS_MAP = {
        "hyperglycemia": {
            "title": "Blood Sugar Management",
            "description": "Monitor carbohydrate intake, exercise regularly, and follow your doctor's medication plan."
        },
        "anemia": {
            "title": "Iron and Nutrition",
            "description": "Include iron-rich foods like spinach, red meat, and beans. Consider iron supplements if prescribed."
        },
        "high_cholesterol": {
            "title": "Heart Health",
            "description": "Reduce saturated fats, increase fiber intake, exercise regularly, and maintain healthy weight."
        },
        "neutrophilia": {
            "title": "Infection Monitoring",
            "description": "Monitor for signs of infection. Follow up with your doctor for further evaluation."
        },
        "general_high": {
            "title": "Follow-up Required",
            "description": "Schedule an appointment with your healthcare provider to discuss these results."
        }
    }
    
    @staticmethod
    def generate_recommendations(abnormalities: List[Dict], conditions: List[str]) -> List[Dict]:
        """Generate recommendations based on abnormalities and conditions"""
        recommendations = []
        added_titles = set()
        
        # Recommendations based on detected conditions
        for condition in conditions:
            if condition in RecommendationService.RECOMMENDATIONS_MAP:
                rec = RecommendationService.RECOMMENDATIONS_MAP[condition]
                if rec["title"] not in added_titles:
                    recommendations.append(rec)
                    added_titles.add(rec["title"])
        
        # Recommendations based on abnormality severity
        high_severity = [a for a in abnormalities if a["severity"] == "High"]
        if high_severity and "Follow-up Required" not in added_titles:
            recommendations.append(RecommendationService.RECOMMENDATIONS_MAP["general_high"])
            added_titles.add("Follow-up Required")
        
        # General recommendations
        if not recommendations:
            recommendations.append({
                "title": "Maintain Healthy Lifestyle",
                "description": "Continue regular check-ups, balanced diet, and physical activity."
            })
        
        # Add hydration recommendation
        if len(abnormalities) > 0 and "Stay Hydrated" not in added_titles:
            recommendations.append({
                "title": "Stay Hydrated",
                "description": "Drink adequate water throughout the day to support overall health."
            })
        
        return recommendations[:5]  # Limit to 5 recommendations
