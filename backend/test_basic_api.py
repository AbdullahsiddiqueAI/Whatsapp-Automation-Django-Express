#!/usr/bin/env python3
"""
Basic API test script (no OpenAI API key required)
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"


def test_api_info():
    """Test the API info endpoint"""
    print("Testing API Info...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("✅ API info endpoint working")
            data = response.json()
            print(f"API Name: {data.get('name')}")
            print(f"Version: {data.get('version')}")
        else:
            print(f"❌ API info endpoint failed: {response.text}")
    except Exception as e:
        print(f"❌ API info endpoint error: {e}")
    print("-" * 50)


def test_profiles_endpoint():
    """Test the profiles endpoint"""
    print("Testing Profiles Endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/profiles/")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Profiles endpoint working")
            profiles = response.json()
            print(f"Found {len(profiles)} profiles")
        else:
            print(f"❌ Profiles endpoint failed: {response.text}")
    except Exception as e:
        print(f"❌ Profiles endpoint error: {e}")
    print("-" * 50)


def test_process_endpoint_without_ai():
    """Test the process endpoint structure (without AI processing)"""
    print("Testing Process Endpoint Structure...")
    try:
        # Test with invalid data to see error handling
        response = requests.post(
            f"{BASE_URL}/process/",
            json={"invalid_field": "test"},
            headers={"Content-Type": "application/json"},
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 400:
            print("✅ Process endpoint error handling working")
            print("Expected validation error for missing 'content' field")
        else:
            print(f"Unexpected response: {response.text}")
    except Exception as e:
        print(f"❌ Process endpoint error: {e}")
    print("-" * 50)


def test_server_connectivity():
    """Test basic server connectivity"""
    print("Testing Server Connectivity...")
    try:
        response = requests.get("http://127.0.0.1:8000/admin/")
        print(f"✅ Server is running (Admin status: {response.status_code})")
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running. Please start with: python manage.py runserver")
        return False
    except Exception as e:
        print(f"❌ Server connectivity error: {e}")
        return False
    return True


if __name__ == "__main__":
    print("Starting Basic API Tests...")
    print("=" * 50)

    # Test server connectivity first
    if not test_server_connectivity():
        print("❌ Cannot proceed without server running")
        exit(1)

    # Test API endpoints
    test_api_info()
    test_profiles_endpoint()
    test_process_endpoint_without_ai()

    print("Basic API Tests Completed!")
    print("\nNote: To test AI processing, you need to:")
    print("1. Set up your OpenAI API key: python setup_api_key.py")
    print("2. Run the full test: python test_api.py")
