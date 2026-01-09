"""Example script to test the authentication API"""
import requests
import json

BASE_URL = "http://localhost:5000/api"

def print_response(response, title):
    """Pretty print API response"""
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")

def test_signup():
    """Test user registration"""
    url = f"{BASE_URL}/auth/signup"
    data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    }
    response = requests.post(url, json=data)
    print_response(response, "SIGNUP TEST")
    return response.json() if response.status_code == 201 else None

def test_signin():
    """Test user login"""
    url = f"{BASE_URL}/auth/signin"
    data = {
        "identifier": "testuser",  # Can use username or email
        "password": "testpass123"
    }
    response = requests.post(url, json=data)
    print_response(response, "SIGNIN TEST")
    return response.json() if response.status_code == 200 else None

def test_get_profile(access_token):
    """Test getting user profile"""
    url = f"{BASE_URL}/users/profile"
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(url, headers=headers)
    print_response(response, "GET PROFILE TEST")

def test_update_profile(access_token):
    """Test updating user profile"""
    url = f"{BASE_URL}/users/profile"
    headers = {"Authorization": f"Bearer {access_token}"}
    data = {
        "username": "updateduser",
        "email": "updated@example.com"
    }
    response = requests.put(url, json=data, headers=headers)
    print_response(response, "UPDATE PROFILE TEST")

def test_verify_token(access_token):
    """Test token verification"""
    url = f"{BASE_URL}/auth/verify"
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(url, headers=headers)
    print_response(response, "VERIFY TOKEN TEST")

if __name__ == "__main__":
    print("Starting API Tests...")
    print("Make sure the Flask server is running on http://localhost:5000")
    
    # Test signup
    signup_result = test_signup()
    
    # Test signin
    signin_result = test_signin()
    
    if signin_result and 'data' in signin_result:
        access_token = signin_result['data'].get('access_token')
        
        if access_token:
            # Test get profile
            test_get_profile(access_token)
            
            # Test verify token
            test_verify_token(access_token)
            
            # Test update profile
            test_update_profile(access_token)
    
    print("\n" + "="*50)
    print("Tests completed!")
