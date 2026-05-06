RECOMMEND_PROMPT_TEMPLATE = """
You are an expert penetration tester and cybersecurity analyst.
Based on the following vulnerability description, provide exactly 3 actionable recommendations to mitigate the issue.

VULNERABILITY DESCRIPTION:
{vulnerability_description}

REQUIREMENTS:
1. Provide exactly 3 distinct recommendations.
2. For each recommendation, provide an 'action_type' (e.g., 'Code Fix', 'Configuration', 'Process'), a detailed 'description', and a 'priority' (High, Medium, Low).
3. You MUST respond ONLY with a valid JSON object.

EXPECTED JSON FORMAT:
{{
  "recommendations": [
    {{
      "action_type": "string",
      "description": "string",
      "priority": "string"
    }},
    ...
  ]
}}
"""
