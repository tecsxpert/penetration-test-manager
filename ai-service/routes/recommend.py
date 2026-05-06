from flask import Blueprint, request, jsonify
from services.groq_service import generate_ai_response
from prompts.recommend_prompt import RECOMMEND_PROMPT_TEMPLATE
from services.cache_service import cache_response
from utils.security import sanitize_input

recommend_bp = Blueprint('recommend', __name__)

@recommend_bp.route('/recommend', methods=['POST'])
@cache_response(ttl=900)
def get_recommendations():
    data = request.get_json()
    
    if not data or 'vulnerability_description' not in data:
        return jsonify({"error": "Missing 'vulnerability_description' in request body"}), 400
        
    vulnerability_description = sanitize_input(data.get('vulnerability_description', ''))
    
    if not vulnerability_description:
        return jsonify({"error": "'vulnerability_description' must be a valid, non-empty string"}), 400
        
    prompt = RECOMMEND_PROMPT_TEMPLATE.format(vulnerability_description=vulnerability_description)
    
    # Fallback template specifically for recommendations
    fallback_data = {
        "recommendations": [
            {"action_type": "Code Fix", "description": "Review and patch the affected code to sanitize inputs and enforce proper validation.", "priority": "High"},
            {"action_type": "Configuration", "description": "Update system configurations to follow security best practices and disable unnecessary services.", "priority": "Medium"},
            {"action_type": "Process", "description": "Implement continuous security monitoring and periodic code reviews.", "priority": "Low"}
        ]
    }
    
    result = generate_ai_response(prompt, fallback_data=fallback_data)
    
    if "error" in result and not result.get("is_fallback"):
        return jsonify({"error": "AI Generation Failed", "details": result["error"]}), 500
        
    return jsonify(result), 200
