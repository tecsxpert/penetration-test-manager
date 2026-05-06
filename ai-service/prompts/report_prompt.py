REPORT_PROMPT_TEMPLATE = """
You are an expert penetration tester and cybersecurity analyst.
Based on the following array of vulnerability data, generate a comprehensive executive summary report.

VULNERABILITIES DATA:
{vulnerabilities_data}

REQUIREMENTS:
1. Provide a professional 'title' for the report.
2. Provide a high-level 'summary' of the security posture.
3. Provide an 'overview' of the findings.
4. Extract the 'key_items' that need immediate attention.
5. Provide a set of general 'recommendations'.
6. You MUST respond ONLY with a valid JSON object.

EXPECTED JSON FORMAT:
{{
  "title": "string",
  "summary": "string",
  "overview": "string",
  "key_items": ["string", "string"],
  "recommendations": ["string", "string"]
}}
"""
