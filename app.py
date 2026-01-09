"""Main Flask application entry point"""
from flask import Flask
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
from config import config
from models import db, bcrypt
from routes.auth_routes import auth_bp
from routes.user_routes import user_bp
from utils.error_handlers import register_error_handlers

# Load environment variables from .env file
load_dotenv()


def create_app(config_name='default'):
    """Application factory pattern for creating Flask app"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Ensure JWT_SECRET_KEY is set (Flask-JWT-Extended requirement)
    if not app.config.get('JWT_SECRET_KEY'):
        app.config['JWT_SECRET_KEY'] = app.config.get('SECRET_KEY')
    
    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt = JWTManager(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(user_bp, url_prefix='/api/users')
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    return app


if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True, host='0.0.0.0', port=5001)
