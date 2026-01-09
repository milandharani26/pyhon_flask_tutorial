# Flask Authentication API

A production-ready Flask authentication API with class-based views, JWT authentication, and SQL database support.

## Features

- ✅ User registration (signup)
- ✅ User login (signin)
- ✅ JWT token-based authentication
- ✅ Token refresh mechanism
- ✅ User profile management
- ✅ Password change
- ✅ Account deactivation
- ✅ Class-based view architecture
- ✅ Input validation
- ✅ Error handling
- ✅ SQL database support (SQLite, PostgreSQL, MySQL)

## Project Structure

```
python-tutorial/
├── app.py                 # Main application entry point
├── config.py              # Configuration classes
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py     # Authentication endpoints
│   └── user_routes.py     # User management endpoints
└── utils/
    ├── __init__.py
    ├── validators.py      # Input validation
    ├── response.py        # Standardized responses
    ├── decorators.py      # Custom decorators
    └── error_handlers.py  # Global error handlers
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

3. Update `.env` with your configuration values.

## Running the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication Endpoints (`/api/auth`)

#### Sign Up
- **POST** `/api/auth/signup`
- **Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "password123"
}
```

#### Sign In
- **POST** `/api/auth/signin`
- **Body:**
```json
{
  "identifier": "johndoe",  // username or email
  "password": "password123"
}
```

#### Refresh Token
- **POST** `/api/auth/refresh`
- **Headers:** `Authorization: Bearer <refresh_token>`

#### Logout
- **POST** `/api/auth/logout`
- **Headers:** `Authorization: Bearer <access_token>`

#### Verify Token
- **GET** `/api/auth/verify`
- **Headers:** `Authorization: Bearer <access_token>`

### User Endpoints (`/api/users`)

#### Get Profile
- **GET** `/api/users/profile`
- **Headers:** `Authorization: Bearer <access_token>`

#### Update Profile
- **PUT** `/api/users/profile`
- **Headers:** `Authorization: Bearer <access_token>`
- **Body:**
```json
{
  "username": "newusername",
  "email": "newemail@example.com"
}
```

#### Deactivate Account
- **DELETE** `/api/users/profile`
- **Headers:** `Authorization: Bearer <access_token>`

#### Get User by ID
- **GET** `/api/users/<user_id>`
- **Headers:** `Authorization: Bearer <access_token>`

#### Change Password
- **POST** `/api/users/change-password`
- **Headers:** `Authorization: Bearer <access_token>`
- **Body:**
```json
{
  "old_password": "oldpass123",
  "new_password": "newpass123"
}
```

## Example Usage

### Sign Up
```bash
curl -X POST http://localhost:5000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Sign In
```bash
curl -X POST http://localhost:5000/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{
    "identifier": "johndoe",
    "password": "password123"
  }'
```

### Get Profile
```bash
curl -X GET http://localhost:5000/api/users/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Response Format

### Success Response
```json
{
  "success": true,
  "data": {
    "message": "Operation successful",
    "user": {...}
  }
}
```

### Error Response
```json
{
  "success": false,
  "error": "Error message"
}
```

## Database

The application uses SQLAlchemy ORM and supports:
- SQLite (default)
- PostgreSQL
- MySQL

Configure the database URL in `.env` file.

## Security Features

- Password hashing with bcrypt
- JWT token-based authentication
- Input validation
- SQL injection protection (via SQLAlchemy ORM)
- Token expiration
- Account deactivation

## Development

The application uses:
- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM
- **Flask-JWT-Extended** - JWT authentication
- **Flask-Bcrypt** - Password hashing
- **Class-based views** - Using Flask's MethodView

## License

MIT
