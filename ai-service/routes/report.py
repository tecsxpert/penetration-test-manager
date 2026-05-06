from flask import Blueprint, request, jsonify
from services.groq_service import generate_ai_response
from prompts.report_prompt import REPORT_PROMPT_TEMPLATE
import json
from services.cache_service import cache_response
from utils.security import sanitize_input

report_bp = Blueprint('report', __name__)

@report_bp.route('/generate-report', methods=['POST'])
@cache_response(ttl=900)
def generate_report():
    data = request.get_json()
    
    if not data or 'vulnerabilities' not in data:
        return jsonify({"error": "Missing 'vulnerabilities' in request body"}), 400
        
    vulnerabilities = data.get('vulnerabilities', [])
    
    if not isinstance(vulnerabilities, list) or len(vulnerabilities) == 0:
        return jsonify({"error": "'vulnerabilities' must be a non-empty array"}), 400
        
    # Sanitize each item if it's a string, or convert dicts to safe JSON strings
    safe_vulnerabilities = []
    for v in vulnerabilities:
        if isinstance(v, dict):
            safe_v = {k: sanitize_input(str(val)) for k, val in v.items()}
            safe_vulnerabilities.append(safe_v)
        else:
            safe_vulnerabilities.append(sanitize_input(str(v)))
            
    prompt = REPORT_PROMPT_TEMPLATE.format(vulnerabilities_data=json.dumps(safe_vulnerabilities))
    
    fallback_data = {
        "title": "Automated Security Assessment Report",
        "summary": "An automated security assessment was conducted. Several vulnerabilities were identified requiring attention.",
        "overview": "The assessment reviewed the provided scope and found potential risks that could impact system integrity.",
        "key_items": ["Review high severity vulnerabilities", "Patch outdated software", "Implement stricter access controls"],
        "recommendations": ["Conduct regular security training", "Implement automated security scanning in CI/CD pipeline"]
    }
    
    result = generate_ai_response(prompt, fallback_data=fallback_data)
    
    if "error" in result and not result.get("is_fallback"):
        return jsonify({"error": "AI Generation Failed", "details": result["error"]}), 500
        
    return jsonify(result), 200
