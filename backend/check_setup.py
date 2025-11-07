#!/usr/bin/env python3
"""
Check Django setup and identify issues
"""

import os
import sys
import django
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

# Set Django settings
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")

try:
    django.setup()
    print("✅ Django setup successful")
except Exception as e:
    print(f"❌ Django setup failed: {e}")
    sys.exit(1)

# Test imports
try:
    from rishta.models import RishtaProfile

    print("✅ Models import successful")
except Exception as e:
    print(f"❌ Models import failed: {e}")

try:
    from rishta.serializers import RishtaProfileSerializer, MessageProcessSerializer

    print("✅ Serializers import successful")
except Exception as e:
    print(f"❌ Serializers import failed: {e}")

try:
    from rishta.views import (
        ProcessMessageView,
        RishtaProfileListView,
        RishtaProfileDetailView,
    )

    print("✅ Views import successful")
except Exception as e:
    print(f"❌ Views import failed: {e}")

try:
    from rishta.AI_gents import extract_profile

    print("✅ AI agents import successful")
except Exception as e:
    print(f"❌ AI agents import failed: {e}")

# Test URL configuration
try:
    from django.urls import reverse
    from backend.urls import urlpatterns

    print("✅ URL configuration successful")
except Exception as e:
    print(f"❌ URL configuration failed: {e}")

print("\n🎉 All checks completed!")
