"""Authentication routes with class-based views"""
from flask import Blueprint, request, jsonify
from flask.views import MethodView
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, get_jwt
from models import db, User
from utils.validators import validate_signup, validate_signin
from utils.response import success_response, error_response
from utils.decorators import handle_exceptions

auth_bp = Blueprint('auth', __name__)


class SignupView(MethodView):
    """Handle user registration"""
    
    @handle_exceptions
    def post(self):
        """Register a new user"""
        data = request.get_json()
        
        # Validate input
        validation_error = validate_signup(data)
        if validation_error:
            return error_response(validation_error, 400)
        
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            return error_response('Username already exists', 409)
        
        if User.query.filter_by(email=email).first():
            return error_response('Email already exists', 409)
        
        # Create new user
        try:
            user = User(username=username, email=email, password=password)
            db.session.add(user)
            db.session.commit()
            
            # Generate tokens (identity must be a string)
            access_token = create_access_token(identity=str(user.id))
            refresh_token = create_refresh_token(identity=str(user.id))
            
            return success_response({
                'message': 'User registered successfully',
                'user': user.to_dict(),
                'access_token': access_token,
                'refresh_token': refresh_token
            }, 201)
        except Exception as e:
            db.session.rollback()
            return error_response(f'Registration failed: {str(e)}', 500)


class SigninView(MethodView):
    """Handle user login"""
    
    @handle_exceptions
    def post(self):
        """Authenticate user and return tokens"""
        data = request.get_json()
        
        # Validate input
        validation_error = validate_signin(data)
        if validation_error:
            return error_response(validation_error, 400)
        
        identifier = data.get('identifier')  # Can be username or email
        password = data.get('password')
        
        # Find user by username or email
        user = User.query.filter(
            (User.username == identifier) | (User.email == identifier)
        ).first()
        
        if not user:
            return error_response('Invalid credentials', 401)
        
        if not user.is_active:
            return error_response('Account is deactivated', 403)
        
        # Verify password
        if not user.check_password(password):
            return error_response('Invalid credentials', 401)
        
        # Generate tokens (identity must be a string)
        access_token = create_access_token(identity=str(user.id))
        refresh_token = create_refresh_token(identity=str(user.id))
        
        return success_response({
            'message': 'Login successful',
            'user': user.to_dict(),
            'access_token': access_token,
            'refresh_token': refresh_token
        })


class RefreshTokenView(MethodView):
    """Handle token refresh"""
    
    @jwt_required(refresh=True)
    @handle_exceptions
    def post(self):
        """Generate new access token from refresh token"""
        current_user_id = get_jwt_identity()  # Returns string
        user = User.query.get(int(current_user_id))  # Convert to int for query
        
        if not user or not user.is_active:
            return error_response('User not found or inactive', 404)
        
        new_access_token = create_access_token(identity=str(user.id))  # Keep as string
        
        return success_response({
            'access_token': new_access_token
        })


class LogoutView(MethodView):
    """Handle user logout"""
    
    @jwt_required()
    @handle_exceptions
    def post(self):
        """Logout user (in production, you'd add token to blacklist)"""
        # In a production app, you'd add the token to a blacklist
        # For now, we'll just return success
        jti = get_jwt()['jti']  # JWT ID for blacklisting
        
        return success_response({
            'message': 'Logout successful'
        })


class VerifyTokenView(MethodView):
    """Verify if token is valid"""
    
    @jwt_required()
    @handle_exceptions
    def get(self):
        """Verify token validity"""
        current_user_id = get_jwt_identity()  # Returns string
        user = User.query.get(int(current_user_id))  # Convert to int for query
        
        if not user or not user.is_active:
            return error_response('Token is invalid or user is inactive', 401)
        
        return success_response({
            'valid': True,
            'user': user.to_dict()
        })


# Register routes
auth_bp.add_url_rule('/signup', view_func=SignupView.as_view('signup'), methods=['POST'])
auth_bp.add_url_rule('/signin', view_func=SigninView.as_view('signin'), methods=['POST'])
auth_bp.add_url_rule('/refresh', view_func=RefreshTokenView.as_view('refresh'), methods=['POST'])
auth_bp.add_url_rule('/logout', view_func=LogoutView.as_view('logout'), methods=['POST'])
auth_bp.add_url_rule('/verify', view_func=VerifyTokenView.as_view('verify'), methods=['GET'])
