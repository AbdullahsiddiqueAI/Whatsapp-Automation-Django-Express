#!/usr/bin/env python3
"""
Simple server test script
"""

import requests
import json


def test_server():
    """Test if the server is running and accessible"""
    base_url = "http://127.0.0.1:8000"

    print("Testing server connectivity...")

    # Test if server is running
    try:
        response = requests.get(f"{base_url}/admin/")
        print(f"✅ Server is running (Admin status: {response.status_code})")
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running. Please start with: python manage.py runserver")
        return False

    # Test API info endpoint
    try:
        response = requests.get(f"{base_url}/api/")
        print(f"API Info endpoint status: {response.status_code}")
        if response.status_code == 200:
            print("✅ API info endpoint working")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        else:
            print(f"❌ API info endpoint failed: {response.text}")
    except Exception as e:
        print(f"❌ API info endpoint error: {e}")

    # Test profiles endpoint
    try:
        response = requests.get(f"{base_url}/api/profiles/")
        print(f"Profiles endpoint status: {response.status_code}")
        if response.status_code == 200:
            print("✅ Profiles endpoint working")
        else:
            print(f"❌ Profiles endpoint failed: {response.text}")
    except Exception as e:
        print(f"❌ Profiles endpoint error: {e}")

    return True


if __name__ == "__main__":
    test_server()
