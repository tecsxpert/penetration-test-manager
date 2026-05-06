import re
import html

def sanitize_input(user_input: str) -> str:
    """Sanitizes user input to prevent basic injection attacks."""
    if not isinstance(user_input, str):
        return ""
    
    # Escape HTML to prevent XSS in logging or reflection
    sanitized = html.escape(user_input)
    
    # Remove potentially dangerous characters that might mess with prompt injection
    # While LLMs are vulnerable to prompt injection, stripping out control chars helps
    sanitized = re.sub(r'[\x00-\x1F\x7F]', '', sanitized)
    
    return sanitized.strip()
