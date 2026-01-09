# JWT Token Troubleshooting

## Error: "Signature verification failed"

This error occurs when the JWT token was signed with a different secret key than what the server is currently using.

### Common Causes:

1. **Token created before .env migration**: If you created a token before moving to `.env` file, it was signed with the old hardcoded secret key.

2. **JWT_SECRET_KEY changed**: If the `JWT_SECRET_KEY` in `.env` is different from when the token was created.

3. **Server restarted with different secret**: If you restarted the server and the secret key changed.

### Solutions:

#### Solution 1: Get a New Token (Recommended)

Simply sign in again to get a new token that matches the current `JWT_SECRET_KEY`:

```bash
curl -X POST http://localhost:5001/api/auth/signin \
  -H "Content-Type: application/json" \
  -d '{"identifier": "johndoe", "password": "password123"}'
```

Use the new `access_token` from the response for logout and other authenticated requests.

#### Solution 2: Check Your .env File

Make sure your `.env` file has the correct `JWT_SECRET_KEY`:

```bash
cat .env | grep JWT_SECRET_KEY
```

#### Solution 3: Verify Token is Valid

Test if your token is valid using the verify endpoint:

```bash
curl -X GET http://localhost:5001/api/auth/verify \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

If this also fails with "Signature verification failed", you definitely need a new token.

### Quick Fix Workflow:

1. **Sign in again** to get a fresh token:
   ```bash
   curl -X POST http://localhost:5001/api/auth/signin \
     -H "Content-Type: application/json" \
     -d '{"identifier": "your_username", "password": "your_password"}'
   ```

2. **Copy the new access_token** from the response

3. **Use the new token** for logout:
   ```bash
   curl -X POST http://localhost:5001/api/auth/logout \
     -H "Authorization: Bearer NEW_ACCESS_TOKEN" \
     -H "Content-Type: application/json"
   ```

### Prevention:

- Always use the same `JWT_SECRET_KEY` in production
- Don't change `JWT_SECRET_KEY` without invalidating all existing tokens
- In production, use a strong, randomly generated secret key

### Generate Secure JWT Secret:

```python
import secrets
print(secrets.token_urlsafe(32))
```

Or via command line:
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```
