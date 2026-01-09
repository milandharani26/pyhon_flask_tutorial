"""Custom decorators for error handling"""
from functools import wraps
from utils.response import error_response


def handle_exceptions(f):
    """Decorator to handle exceptions in view methods"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except ValueError as e:
            return error_response(str(e), 400)
        except Exception as e:
            return error_response(f'Internal server error: {str(e)}', 500)
    return decorated_function
