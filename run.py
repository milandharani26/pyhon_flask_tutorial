"""Script to run the Flask application"""
from app import create_app
import os

if __name__ == '__main__':
    # Get environment from .env or default to development
    env = os.environ.get('FLASK_ENV', 'development')
    app = create_app(env)
    
    print(f"Starting Flask application in {env} mode...")
    print(f"API will be available at http://localhost:5001")
    print(f"API Documentation: http://localhost:5001/api/auth/signup")
    
    app.run(debug=(env == 'development'), host='0.0.0.0', port=5001)
