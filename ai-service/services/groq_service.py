import os
import json
import logging
from datetime import datetime, timezone
from groq import Groq

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    client = Groq()
except Exception:
    client = None

def generate_ai_response(prompt: str, fallback_data: dict = None) -> dict:
    # If client is not initialized or Groq fails, we use the fallback mechanism
    use_fallback = False
    error_msg = None
    
    if not client:
        use_fallback = True
        error_msg = "Groq client not initialized. Check GROQ_API_KEY environment variable."
    else:
        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model="llama3-8b-8192",
                response_format={"type": "json_object"},
                timeout=2.0 # Enforce performance target (<2s)
            )
            
            response_content = chat_completion.choices[0].message.content
            response_data = json.loads(response_content)
            
            # Ensure generated_at is present
            if "generated_at" not in response_data:
                response_data["generated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                
            response_data["is_fallback"] = False
            return response_data
            
        except Exception as e:
            logger.error(f"Groq API Error: {str(e)}")
            use_fallback = True
            error_msg = str(e)
            
    if use_fallback and fallback_data:
        logger.warning("Using fallback response due to AI failure.")
        fallback_data["is_fallback"] = True
        if "generated_at" not in fallback_data:
            fallback_data["generated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        return fallback_data
        
    return {"error": error_msg or "AI Generation Failed", "is_fallback": False}
