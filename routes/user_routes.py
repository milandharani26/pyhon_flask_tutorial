"""User management routes with class-based views"""
from flask import Blueprint, request, jsonify
from flask.views import MethodView
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, User
from utils.validators import validate_update_profile
from utils.response import success_response, error_response
from utils.decorators import handle_exceptions

user_bp = Blueprint('user', __name__)


class ProfileView(MethodView):
    """Handle user profile operations"""
    
    @jwt_required()
    @handle_exceptions
    def get(self):
        """Get current user profile"""
        current_user_id = get_jwt_identity()  # Returns string
        user = User.query.get(int(current_user_id))  # Convert to int for query
        
        if not user:
            return error_response('User not found', 404)
        
        return success_response({
            'user': user.to_dict()
        })
    
    @jwt_required()
    @handle_exceptions
    def put(self):
        """Update current user profile"""
        current_user_id = get_jwt_identity()  # Returns string
        user = User.query.get(int(current_user_id))  # Convert to int for query
        
        if not user:
            return error_response('User not found', 404)
        
        data = request.get_json()
        
        # Validate input
        validation_error = validate_update_profile(data)
        if validation_error:
            return error_response(validation_error, 400)
        
        # Update fields
        if 'username' in data:
            # Check if username is already taken
            existing_user = User.query.filter_by(username=data['username']).first()
            if existing_user and existing_user.id != user.id:
                return error_response('Username already exists', 409)
            user.username = data['username']
        
        if 'email' in data:
            # Check if email is already taken
            existing_user = User.query.filter_by(email=data['email']).first()
            if existing_user and existing_user.id != user.id:
                return error_response('Email already exists', 409)
            user.email = data['email']
        
        if 'password' in data:
            user.set_password(data['password'])
        
        try:
            db.session.commit()
            return success_response({
                'message': 'Profile updated successfully',
                'user': user.to_dict()
            })
        except Exception as e:
            db.session.rollback()
            return error_response(f'Update failed: {str(e)}', 500)
    
    @jwt_required()
    @handle_exceptions
    def delete(self):
        """Deactivate current user account"""
        current_user_id = get_jwt_identity()  # Returns string
        user = User.query.get(int(current_user_id))  # Convert to int for query
        
        if not user:
            return error_response('User not found', 404)
        
        user.is_active = False
        try:
            db.session.commit()
            return success_response({
                'message': 'Account deactivated successfully'
            })
        except Exception as e:
            db.session.rollback()
            return error_response(f'Deactivation failed: {str(e)}', 500)


class UserByIdView(MethodView):
    """Handle operations on specific user by ID"""
    
    @jwt_required()
    @handle_exceptions
    def get(self, user_id):
        """Get user by ID (public info only)"""
        user = User.query.get(user_id)
        
        if not user:
            return error_response('User not found', 404)
        
        # Return public info only
        user_dict = user.to_dict()
        return success_response({
            'user': user_dict
        })


class ChangePasswordView(MethodView):
    """Handle password change"""
    
    @jwt_required()
    @handle_exceptions
    def post(self):
        """Change user password"""
        current_user_id = get_jwt_identity()  # Returns string
        user = User.query.get(int(current_user_id))  # Convert to int for query
        
        if not user:
            return error_response('User not found', 404)
        
        data = request.get_json()
        
        if not data or 'old_password' not in data or 'new_password' not in data:
            return error_response('old_password and new_password are required', 400)
        
        old_password = data.get('old_password')
        new_password = data.get('new_password')
        
        # Verify old password
        if not user.check_password(old_password):
            return error_response('Current password is incorrect', 401)
        
        # Validate new password
        if len(new_password) < 6:
            return error_response('New password must be at least 6 characters', 400)
        
        # Update password
        user.set_password(new_password)
        try:
            db.session.commit()
            return success_response({
                'message': 'Password changed successfully'
            })
        except Exception as e:
            db.session.rollback()
            return error_response(f'Password change failed: {str(e)}', 500)


class UsersListView(MethodView):
    """Handle listing all users"""
    
    @jwt_required()
    @handle_exceptions
    def get(self):
        """Get list of all users with optional pagination and filtering"""
        # Get query parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        search = request.args.get('search', '', type=str)
        active_only = request.args.get('active_only', 'false', type=str).lower() == 'true'
        
        # Limit per_page to prevent excessive queries
        per_page = min(per_page, 100)  # Max 100 per page
        
        # Build query
        query = User.query
        
        # Filter by active status if requested
        if active_only:
            query = query.filter_by(is_active=True)
        
        # Search by username or email if search term provided
        if search:
            search_term = f'%{search}%'
            query = query.filter(
                (User.username.like(search_term)) | 
                (User.email.like(search_term))
            )
        
        # Order by created_at (newest first)
        query = query.order_by(User.created_at.desc())
        
        # Paginate results
        pagination = query.paginate(
            page=page,
            per_page=per_page,
            error_out=False
        )
        
        # Convert users to dictionaries
        users = [user.to_dict() for user in pagination.items]
        
        return success_response({
            'users': users,
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total_pages': pagination.pages,
                'total_items': pagination.total,
                'has_next': pagination.has_next,
                'has_prev': pagination.has_prev
            }
        })


# Register routes
user_bp.add_url_rule('/profile', view_func=ProfileView.as_view('profile'), methods=['GET', 'PUT', 'DELETE'])
user_bp.add_url_rule('/list', view_func=UsersListView.as_view('users_list'), methods=['GET'])
user_bp.add_url_rule('/<int:user_id>', view_func=UserByIdView.as_view('user_by_id'), methods=['GET'])
user_bp.add_url_rule('/change-password', view_func=ChangePasswordView.as_view('change_password'), methods=['POST'])
