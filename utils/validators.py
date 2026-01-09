"""Input validation utilities"""
import re


def validate_email(email):
    """Validate email format"""
    if not email:
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_username(username):
    """Validate username format"""
    if not username:
        return False
    # Username should be 3-30 characters, alphanumeric and underscores only
    pattern = r'^[a-zA-Z0-9_]{3,30}$'
    return re.match(pattern, username) is not None


def validate_signup(data):
    """Validate signup data"""
    if not data:
        return 'Request body is required'
    
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    
    if not username:
        return 'Username is required'
    
    if not validate_username(username):
        return 'Username must be 3-30 characters and contain only letters, numbers, and underscores'
    
    if not email:
        return 'Email is required'
    
    if not validate_email(email):
        return 'Invalid email format'
    
    if not password:
        return 'Password is required'
    
    if len(password) < 6:
        return 'Password must be at least 6 characters'
    
    return None


def validate_signin(data):
    """Validate signin data"""
    if not data:
        return 'Request body is required'
    
    identifier = data.get('identifier')
    password = data.get('password')
    
    if not identifier:
        return 'Username or email is required'
    
    if not password:
        return 'Password is required'
    
    return None


def validate_update_profile(data):
    """Validate profile update data"""
    if not data:
        return 'Request body is required'
    
    if 'username' in data:
        if not validate_username(data['username']):
            return 'Username must be 3-30 characters and contain only letters, numbers, and underscores'
    
    if 'email' in data:
        if not validate_email(data['email']):
            return 'Invalid email format'
    
    if 'password' in data:
        if len(data['password']) < 6:
            return 'Password must be at least 6 characters'
    
    return None
