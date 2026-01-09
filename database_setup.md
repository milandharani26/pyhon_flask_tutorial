# Database Setup Guide

## Configuration

The application is now configured to use MySQL by default with your password `admin@123`.

## Default Database Settings

- **Database Type**: MySQL
- **Username**: root
- **Password**: admin@123
- **Host**: localhost
- **Port**: 3306
- **Database Name**: auth_app

## Setup Steps

### 1. Create the Database

First, create the database in MySQL:

```sql
CREATE DATABASE auth_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Or using MySQL command line:
```bash
mysql -u root -p
# Enter password: admin@123
CREATE DATABASE auth_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- PyMySQL (MySQL driver)
- psycopg2-binary (PostgreSQL driver, optional)

### 3. Configure Environment Variables (Optional)

You can customize the database connection by setting environment variables:

```bash
export DB_USER=root
export DB_PASSWORD=admin@123
export DB_HOST=localhost
export DB_PORT=3306
export DB_NAME=auth_app
export DB_TYPE=mysql
```

Or create a `.env` file:
```
DB_USER=root
DB_PASSWORD=admin@123
DB_HOST=localhost
DB_PORT=3306
DB_NAME=auth_app
DB_TYPE=mysql
```

### 4. Run the Application

```bash
python app.py
```

The application will automatically create the necessary tables when it starts.

## Using PostgreSQL Instead

If you want to use PostgreSQL instead of MySQL:

1. Set environment variable:
```bash
export DB_TYPE=postgresql
```

2. Update connection details:
```bash
export DB_USER=your_postgres_user
export DB_PASSWORD=admin@123
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=auth_app
```

3. Create the database:
```sql
CREATE DATABASE auth_app;
```

## Direct Database URL

You can also provide a complete database URL:

```bash
export DATABASE_URL=mysql+pymysql://root:admin@123@localhost:3306/auth_app
```

Or for PostgreSQL:
```bash
export DATABASE_URL=postgresql://postgres:admin@123@localhost:5432/auth_app
```

## Troubleshooting

### Connection Issues

1. **Check MySQL is running:**
```bash
mysql -u root -p
# Enter password: admin@123
```

2. **Verify database exists:**
```sql
SHOW DATABASES;
```

3. **Check user permissions:**
```sql
SHOW GRANTS FOR 'root'@'localhost';
```

### Common Errors

- **Access denied**: Check username and password
- **Database doesn't exist**: Create the database first
- **Connection refused**: Check if MySQL server is running

## Testing the Connection

After starting the app, try to sign up a user:
```bash
curl -X POST http://localhost:5000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123"
  }'
```

If successful, the user will be stored in your MySQL database!
