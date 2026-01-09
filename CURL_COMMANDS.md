# API Curl Commands Reference

All endpoints are available at `http://localhost:5001`

## Authentication Endpoints

### 1. Sign Up
```bash
curl -X POST http://localhost:5001/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### 2. Sign In
```bash
curl -X POST http://localhost:5001/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{
    "identifier": "johndoe",
    "password": "password123"
  }'
```

### 3. Logout
```bash
curl -X POST http://localhost:5001/api/auth/logout \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE" \
  -H "Content-Type: application/json"
```

### 4. Refresh Token
```bash
curl -X POST http://localhost:5001/api/auth/refresh \
  -H "Authorization: Bearer YOUR_REFRESH_TOKEN_HERE" \
  -H "Content-Type: application/json"
```

### 5. Verify Token
```bash
curl -X GET http://localhost:5001/api/auth/verify \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

## User Management Endpoints

### 6. Get Profile
```bash
curl -X GET http://localhost:5001/api/users/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 7. Update Profile
```bash
curl -X PUT http://localhost:5001/api/users/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "newusername",
    "email": "newemail@example.com"
  }'
```

### 8. Change Password
```bash
curl -X POST http://localhost:5001/api/users/change-password \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "old_password": "password123",
    "new_password": "newpassword123"
  }'
```

### 9. Deactivate Account
```bash
curl -X DELETE http://localhost:5001/api/users/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 10. Get User by ID
```bash
curl -X GET http://localhost:5001/api/users/1 \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 11. Get Users List
```bash
# Get all users (default: 10 per page, page 1)
curl -X GET http://localhost:5001/api/users/list \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 12. Get Users List with Pagination
```bash
# Get page 2 with 20 users per page
curl -X GET "http://localhost:5001/api/users/list?page=2&per_page=20" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 13. Search Users
```bash
# Search users by username or email
curl -X GET "http://localhost:5001/api/users/list?search=john" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 14. Get Active Users Only
```bash
# Get only active users
curl -X GET "http://localhost:5001/api/users/list?active_only=true" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### 15. Combined Filters
```bash
# Search active users with pagination
curl -X GET "http://localhost:5001/api/users/list?search=john&active_only=true&page=1&per_page=10" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

## Complete Workflow Example

### Step 1: Sign Up
```bash
curl -X POST http://localhost:5001/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"username": "johndoe", "email": "john@example.com", "password": "password123"}'
```

**Response will include:**
- `access_token` - Use this for authenticated requests
- `refresh_token` - Use this to get a new access token

### Step 2: Sign In (if you already have an account)
```bash
curl -X POST http://localhost:5001/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{"identifier": "johndoe", "password": "password123"}'
```

**Save the `access_token` from the response!**

### Step 3: Get Profile (using the access_token)
```bash
curl -X GET http://localhost:5001/api/users/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

### Step 4: Logout
```bash
curl -X POST http://localhost:5001/api/auth/logout \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE" \
  -H "Content-Type: application/json"
```

## Notes

- Replace `YOUR_ACCESS_TOKEN_HERE` with the actual token from signup/signin response
- Replace `YOUR_REFRESH_TOKEN_HERE` with the refresh token from signup/signin response
- All authenticated endpoints require the `Authorization: Bearer TOKEN` header
- Tokens expire after 1 hour (access token) or 30 days (refresh token)
