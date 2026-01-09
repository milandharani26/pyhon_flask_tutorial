# Production Deployment Guide

This guide explains how to deploy your Flask authentication API to production using Gunicorn.

## Why Use a Production Server?

The Flask development server (`python app.py`) is **NOT** suitable for production because:
- It's single-threaded and can only handle one request at a time
- It's not secure
- It doesn't handle errors well
- It's not optimized for performance

## Production WSGI Servers

### Option 1: Gunicorn (Recommended for Flask)

Gunicorn is a Python WSGI HTTP Server that's perfect for Flask applications.

### Option 2: uWSGI

More complex but very powerful.

### Option 3: Waitress

Cross-platform, pure Python WSGI server.

---

## Installation

### Install Gunicorn

```bash
pip3 install gunicorn
```

Or add to requirements.txt (already added):
```bash
pip3 install -r requirements.txt
```

---

## Running with Gunicorn

### Basic Command

```bash
gunicorn -w 4 -b 0.0.0.0:5001 app:app
```

Where:
- `-w 4` = 4 worker processes
- `-b 0.0.0.0:5001` = bind to all interfaces on port 5001
- `app:app` = module:application (from app.py)

### Using Configuration File

```bash
gunicorn -c gunicorn_config.py app:app
```

### Recommended Production Command

```bash
gunicorn -w 4 -b 0.0.0.0:5001 --access-logfile - --error-logfile - --log-level info app:app
```

---

## Production Setup Script

Create a `start_production.sh` script:

```bash
#!/bin/bash
# Start Flask app with Gunicorn in production mode

export FLASK_ENV=production
export DB_TYPE=mysql
# Add other environment variables as needed

gunicorn -c gunicorn_config.py app:app
```

Make it executable:
```bash
chmod +x start_production.sh
```

Run it:
```bash
./start_production.sh
```

---

## Environment Variables for Production

Update your `.env` file for production:

```env
FLASK_ENV=production
SECRET_KEY=your-strong-random-secret-key-here
JWT_SECRET_KEY=your-strong-random-jwt-secret-key-here
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=your_db_host
DB_PORT=3306
DB_NAME=your_db_name
DB_TYPE=mysql
```

**Important:** Generate strong secret keys:
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

## Number of Workers

The optimal number of workers is calculated as:
```
workers = (2 × CPU cores) + 1
```

For example:
- 2 CPU cores = 5 workers
- 4 CPU cores = 9 workers
- 8 CPU cores = 17 workers

You can set this in `gunicorn_config.py` or via environment variable:
```bash
export GUNICORN_WORKERS=4
gunicorn -c gunicorn_config.py app:app
```

---

## Running as a Service (Systemd)

### Create systemd service file

Create `/etc/systemd/system/flask-auth-api.service`:

```ini
[Unit]
Description=Flask Authentication API
After=network.target

[Service]
User=your_username
Group=your_group
WorkingDirectory=/path/to/python-tutorial
Environment="PATH=/path/to/venv/bin"
Environment="FLASK_ENV=production"
ExecStart=/path/to/venv/bin/gunicorn -c gunicorn_config.py app:app

[Install]
WantedBy=multi-user.target
```

### Enable and start service

```bash
sudo systemctl daemon-reload
sudo systemctl enable flask-auth-api
sudo systemctl start flask-auth-api
sudo systemctl status flask-auth-api
```

---

## Using with Nginx (Reverse Proxy)

### Nginx Configuration

Create `/etc/nginx/sites-available/flask-auth-api`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable the site:
```bash
sudo ln -s /etc/nginx/sites-available/flask-auth-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

---

## Using with Docker

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5001

CMD ["gunicorn", "-c", "gunicorn_config.py", "app:app"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5001:5001"
    environment:
      - FLASK_ENV=production
    env_file:
      - .env
    depends_on:
      - db

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: admin@123
      MYSQL_DATABASE: auth_app
    volumes:
      - mysql_data:/var/lib/mysql

volumes:
  mysql_data:
```

---

## Monitoring and Logging

### View Gunicorn Logs

```bash
# If logging to files
tail -f /var/log/gunicorn/access.log
tail -f /var/log/gunicorn/error.log

# If logging to stdout (with systemd)
sudo journalctl -u flask-auth-api -f
```

### Process Monitoring

```bash
# Check if Gunicorn is running
ps aux | grep gunicorn

# Check port
netstat -tulpn | grep 5001
```

---

## Performance Tuning

### Gunicorn Settings

Edit `gunicorn_config.py`:

```python
# Increase workers for high traffic
workers = 8

# Use async workers for I/O-bound apps
worker_class = 'gevent'
worker_connections = 1000

# Increase timeout for slow requests
timeout = 60
```

### Database Connection Pooling

Already configured in `config.py`:
```python
SQLALCHEMY_ENGINE_OPTIONS = {
    'pool_pre_ping': True,
    'pool_recycle': 300,
    'pool_size': 10,
    'max_overflow': 20
}
```

---

## Security Checklist

- [ ] Use strong SECRET_KEY and JWT_SECRET_KEY
- [ ] Set FLASK_ENV=production
- [ ] Use HTTPS (SSL/TLS)
- [ ] Keep dependencies updated
- [ ] Use environment variables for secrets
- [ ] Enable firewall rules
- [ ] Regular backups
- [ ] Monitor logs for suspicious activity

---

## Quick Start Commands

### Development
```bash
python3 app.py
```

### Production (Gunicorn)
```bash
gunicorn -c gunicorn_config.py app:app
```

### Production with custom settings
```bash
gunicorn -w 4 -b 0.0.0.0:5001 --access-logfile - --error-logfile - app:app
```

---

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 5001
lsof -i :5001

# Kill the process
kill -9 <PID>
```

### Workers Not Starting
- Check database connection
- Verify environment variables
- Check logs: `tail -f error.log`

### High Memory Usage
- Reduce number of workers
- Check for memory leaks
- Monitor with `htop` or `top`

---

## Additional Resources

- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [Flask Deployment Options](https://flask.palletsprojects.com/en/latest/deploying/)
- [WSGI Servers Comparison](https://www.fullstackpython.com/wsgi-servers.html)
