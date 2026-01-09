#!/bin/bash
# Production startup script for Flask Authentication API

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Set production environment
export FLASK_ENV=production

# Start Gunicorn with production configuration
echo "Starting Flask Authentication API in production mode..."
echo "Using Gunicorn with configuration from gunicorn_config.py"
echo ""

gunicorn -c gunicorn_config.py app:app
