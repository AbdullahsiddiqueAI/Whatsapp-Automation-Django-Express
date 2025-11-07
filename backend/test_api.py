#!/usr/bin/env python3
"""
Test script for the Rishta Profile API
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
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    print("-" * 50)


def test_process_message():
    """Test the message processing endpoint"""
    print("Testing Message Processing...")

    # Sample message content
    sample_content = """
    Name: Aisha Khan
    Age: 25
    Gender: Female
    Marital Status: Single
    Height: 5'4"
    Caste: Syed
    Education: BS Computer Science
    Job: Software Engineer
    Location: Karachi
    Sect: Sunni
    Family Info: Belongs to a respectable family
    Requirements: Looking for a well-educated, religious person
    Phone: 0300-1234567
    """

    data = {"content": sample_content}

    try:
        response = requests.post(
            f"{BASE_URL}/process/",
            json=data,
            headers={"Content-Type": "application/json"},
        )

        print(f"Status: {response.status_code}")
        if response.status_code in [200, 201]:
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            return response.json().get("data", {}).get("id")
        else:
            print(f"Error: {response.text}")
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None
    print("-" * 50)


def test_list_profiles():
    """Test the profile list endpoint"""
    print("Testing Profile List...")
    try:
        response = requests.get(f"{BASE_URL}/profiles/")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            profiles = response.json()
            print(f"Found {len(profiles)} profiles")
            if profiles:
                print(f"First profile: {json.dumps(profiles[0], indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    print("-" * 50)


def test_profile_detail(profile_id):
    """Test the profile detail endpoint"""
    if not profile_id:
        print("No profile ID available for detail test")
        return

    print(f"Testing Profile Detail for ID: {profile_id}...")
    try:
        response = requests.get(f"{BASE_URL}/profiles/{profile_id}/")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        else:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Error: {e}")
    print("-" * 50)


if __name__ == "__main__":
    print("Starting API Tests...")
    print("=" * 50)

    # Test all endpoints
    test_api_info()
    profile_id = test_process_message()
    test_list_profiles()
    test_profile_detail(profile_id)

    print("API Tests Completed!")
