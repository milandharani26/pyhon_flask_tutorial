# Environment Variables Setup

All sensitive configuration is now stored in the `.env` file.

## Files Created

1. **`.env`** - Your actual environment variables (DO NOT commit to git)
2. **`.env.example`** - Template file showing what variables are needed (safe to commit)

## Current Configuration

The `.env` file contains:

```env
# Flask Configuration
SECRET_KEY=dev-secret-key-change-in-production-please-use-random-string
JWT_SECRET_KEY=jwt-secret-key-change-in-production-please-use-random-string

# Database Configuration
DB_USER=root
DB_PASSWORD=admin@123
DB_HOST=localhost
DB_PORT=3306
DB_NAME=auth_app
DB_TYPE=mysql

# Environment
FLASK_ENV=development
```

## How It Works

1. The `config.py` file uses `python-dotenv` to load variables from `.env`
2. All database credentials and secrets are read from environment variables
3. The `.env` file is already in `.gitignore` so it won't be committed

## Updating Configuration

To change any settings, simply edit the `.env` file:

```bash
# Edit the .env file
nano .env
# or
vim .env
# or open in your editor
```

## Security Notes

⚠️ **Important:**
- Never commit the `.env` file to git (it's already in `.gitignore`)
- Change the `SECRET_KEY` and `JWT_SECRET_KEY` in production
- Use strong, random strings for secret keys in production
- The `.env.example` file is safe to commit as it contains no real credentials

## Generating Secure Keys

For production, generate secure random keys:

```python
import secrets
print(secrets.token_urlsafe(32))  # Use this for SECRET_KEY
print(secrets.token_urlsafe(32))  # Use this for JWT_SECRET_KEY
```

Or using command line:
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

## Using Different Databases

### Switch to PostgreSQL:
```env
DB_TYPE=postgresql
DB_PORT=5432
```

### Use Full Database URL:
```env
DATABASE_URL=mysql+pymysql://root:admin%40123@localhost:3306/auth_app
```

## Testing

After updating `.env`, restart your Flask application:

```bash
python3 app.py
```

The application will automatically load the new configuration from `.env`.
