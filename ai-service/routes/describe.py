from flask import Blueprint, request, jsonify
from services.groq_service import generate_ai_response
from prompts.describe_prompt import DESCRIBE_PROMPT_TEMPLATE
from services.cache_service import cache_response
from utils.security import sanitize_input

describe_bp = Blueprint('describe', __name__)

@describe_bp.route('/describe', methods=['POST'])
@cache_response(ttl=900)
def describe_vulnerability():
    data = request.get_json()
    
    if not data or 'vulnerability_input' not in data:
        return jsonify({"error": "Missing 'vulnerability_input' in request body"}), 400
        
    vulnerability_input = sanitize_input(data.get('vulnerability_input', ''))
    
    if not vulnerability_input:
        return jsonify({"error": "'vulnerability_input' must be a valid, non-empty string"}), 400
        
    # Load prompt
    prompt = DESCRIBE_PROMPT_TEMPLATE.format(vulnerability_input=vulnerability_input)
    
    fallback_data = {
        "title": "Fallback Vulnerability Title",
        "description": "Due to AI service unavailability, a detailed description cannot be generated at this time. Please review the raw input.",
        "impact": "Unknown impact.",
        "severity": "Medium"
    }
    
    # Call AI
    result = generate_ai_response(prompt, fallback_data=fallback_data)
    
    if "error" in result and not result.get("is_fallback"):
        return jsonify({"error": "AI Generation Failed", "details": result["error"]}), 500
        
    return jsonify(result), 200
