"""Standardized response utilities"""
from flask import jsonify


def success_response(data, status_code=200, message=None):
    """Create a standardized success response"""
    response = {
        'success': True,
        'data': data
    }
    if message:
        response['message'] = message
    return jsonify(response), status_code


def error_response(message, status_code=400, errors=None):
    """Create a standardized error response"""
    response = {
        'success': False,
        'error': message
    }
    if errors:
        response['errors'] = errors
    return jsonify(response), status_code
