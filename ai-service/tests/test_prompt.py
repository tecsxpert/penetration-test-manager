import sys
import os

# Add the parent directory to sys.path so we can import the prompt
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from prompts.describe_prompt import DESCRIBE_PROMPT_TEMPLATE

def test_prompt_formatting():
    inputs = [
        "SQL injection in the login form user parameter. Allowed bypassing authentication.",
        "Cross-site scripting (XSS) in the search bar. Reflected input without sanitization.",
        "Default admin credentials (admin/admin) found on the Tomcat manager interface.",
        "S3 bucket 'company-public-assets' is configured with public read/write access.",
        "Outdated Apache Struts version vulnerable to CVE-2017-5638 leading to RCE."
    ]

    print("Testing prompt template with 5 real inputs...\n")
    for i, user_input in enumerate(inputs, 1):
        formatted_prompt = DESCRIBE_PROMPT_TEMPLATE.format(vulnerability_input=user_input)
        print(f"--- Input {i} ---")
        print(f"Raw Input: {user_input}")
        print(f"Formatted Prompt Starts With:\n{formatted_prompt[:200]}...\n")

if __name__ == "__main__":
    test_prompt_formatting()
