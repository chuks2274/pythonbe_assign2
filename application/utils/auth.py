import os  # Import operating system module to access environment variables
import jwt  # Import jwt library to encode and decode JSON Web Tokens
from datetime import datetime, timedelta, timezone  # Added timezone for UTC-aware datetime
from functools import wraps  # Import wraps decorator to preserve function metadata
from flask import request, jsonify  # Import request and jsonify from Flask

# Get secret key from env or default to 'supersecret'
SECRET_KEY = os.getenv('SECRET_KEY', 'supersecret')

# Create JWT token for user ID
def encode_token(user_id):
    
    # Payload containing user ID and token expiration time (1 hour UTC)
    payload = {
        'user_id': user_id, 
        'exp': datetime.now(timezone.utc) + timedelta(hours=1)
    }
    # Encode payload as JWT with HS256 algorithm
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

# Ensure valid JWT token and extract user ID for protected routes
def token_required(f):
    @wraps(f) 
    def decorated(*args, **kwargs):
        token = None

        # Check if the request has an Authorization header with a Bearer token
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]  

        # If token not found in header, return error
        if not token:
            return jsonify({'message': 'Token is missing'}), 401

        try:
            # Decode JWT token and extract user ID
            data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            current_user_id = data['user_id']
            
            # Handle expired or invalid JWT token errors with appropriate responses
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Invalid token'}), 401
        
        # Call the wrapped function, passing the current user's ID along with other arguments
        return f(current_user_id, *args, **kwargs)
    # Return the decorated function
    return decorated