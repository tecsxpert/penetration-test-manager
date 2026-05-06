DESCRIBE_PROMPT_TEMPLATE = """
You are an expert penetration tester and cybersecurity analyst.
Your task is to analyze the following vulnerability information and provide a detailed, structured description suitable for a formal penetration testing report.

VULNERABILITY INPUT:
{vulnerability_input}

REQUIREMENTS:
1. Provide a professional, objective description of the vulnerability.
2. Explain the potential impact and risk to the system.
3. Keep the language clear and concise.
4. You MUST respond ONLY with a valid JSON object. Do not include any markdown formatting like ```json or any other text outside the JSON.

EXPECTED JSON FORMAT:
{{
  "title": "A concise, professional title for the vulnerability",
  "description": "Detailed technical description of the issue",
  "impact": "Explanation of what an attacker could achieve",
  "severity": "Low, Medium, High, or Critical based on standard CVSS guidelines",
  "generated_at": "YYYY-MM-DDTHH:MM:SSZ"
}}
"""
