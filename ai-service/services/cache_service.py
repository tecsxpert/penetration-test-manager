import os
import json
import hashlib
import redis
from functools import wraps
from flask import request

# Initialize Redis
redis_client = None
try:
    redis_url = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
    redis_client = redis.from_url(redis_url)
except Exception:
    pass

def cache_response(ttl=900):
    """Cache decorator for Flask routes using Redis with SHA256 keys. Default TTL is 15 mins."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not redis_client:
                return f(*args, **kwargs)
                
            # Create a unique cache key using SHA256 of the path and request body
            request_data = request.get_data()
            key_string = f"{request.path}:{request_data.decode('utf-8') if request_data else ''}"
            cache_key = hashlib.sha256(key_string.encode('utf-8')).hexdigest()
            
            try:
                cached_response = redis_client.get(cache_key)
                if cached_response:
                    return json.loads(cached_response)
            except Exception:
                pass
                
            response = f(*args, **kwargs)
            
            # If the response is a tuple (Flask return), extract the JSON payload
            if isinstance(response, tuple) and len(response) == 2 and response[1] == 200:
                try:
                    redis_client.setex(cache_key, ttl, response[0].get_data(as_text=True))
                except Exception:
                    pass
                    
            return response
        return decorated_function
    return decorator
