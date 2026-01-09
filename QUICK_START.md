# Quick Start Guide

## Step 1: Install Dependencies

**On macOS, use `pip3` instead of `pip`:**

```bash
pip3 install --user --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

**Or if you get permission errors, try:**
```bash
python3 -m pip install --user --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

**Note:** If `psycopg2-binary` fails (PostgreSQL driver), you can skip it since we're using MySQL. Install without it:
```bash
pip3 install --user --trusted-host pypi.org --trusted-host files.pythonhosted.org Flask==3.0.0 Flask-SQLAlchemy==3.1.1 Flask-JWT-Extended==4.6.0 Flask-Bcrypt==1.0.1 python-dotenv==1.0.0 Werkzeug==3.0.1 requests==2.31.0 PyMySQL==1.1.0
```

## Step 2: Create MySQL Database (if not exists)

```bash
mysql -u root -p
# Enter password: admin@123
```

Then in MySQL:
```sql
CREATE DATABASE IF NOT EXISTS auth_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

## Step 3: Run the Application

### Option 1: Using app.py
```bash
python3 app.py
```

### Option 2: Using run.py
```bash
python3 run.py
```

The server will start at: `http://localhost:5000`

## Step 4: Test Sign Up API

### Using curl (Sign Up):
```bash
curl -X POST http://localhost:5000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Using curl (Sign In):
```bash
curl -X POST http://localhost:5000/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{
    "identifier": "johndoe",
    "password": "password123"
  }'
```

### Using curl (Get Profile - requires token):
```bash
curl -X GET http://localhost:5000/api/users/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

## All API Endpoints

### Authentication
- **Sign Up**: `POST /api/auth/signup`
- **Sign In**: `POST /api/auth/signin`
- **Refresh Token**: `POST /api/auth/refresh`
- **Logout**: `POST /api/auth/logout`
- **Verify Token**: `GET /api/auth/verify`

### User Management
- **Get Profile**: `GET /api/users/profile`
- **Update Profile**: `PUT /api/users/profile`
- **Delete Account**: `DELETE /api/users/profile`
- **Change Password**: `POST /api/users/change-password`
- **Get User by ID**: `GET /api/users/<user_id>`
