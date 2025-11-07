#!/usr/bin/env python3
"""
Setup script for the Rishta Profile API
"""

import subprocess
import sys
import os


def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(
            command, shell=True, check=True, capture_output=True, text=True
        )
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False


def main():
    print("🚀 Setting up Rishta Profile API...")
    print("=" * 50)

    # Check if we're in the right directory
    if not os.path.exists("manage.py"):
        print("❌ Please run this script from the backend directory")
        sys.exit(1)

    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        print("❌ Failed to install dependencies")
        sys.exit(1)

    # Install langchain-openai specifically
    if not run_command(
        "pip install --upgrade langchain-openai", "Upgrading langchain-openai"
    ):
        print("⚠️  Warning: Failed to upgrade langchain-openai")

    # Run migrations
    if not run_command("python manage.py migrate", "Running database migrations"):
        print("❌ Failed to run migrations")
        sys.exit(1)

    # Test Django setup
    if not run_command("python check_setup.py", "Testing Django setup"):
        print("❌ Django setup test failed")
        sys.exit(1)

    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Start the server: python manage.py runserver")
    print("2. Test the API: python test_api.py")
    print("3. Check server status: python test_server.py")


if __name__ == "__main__":
    main()
