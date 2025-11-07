from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view
from django.http import JsonResponse
from .models import RishtaProfile
from .serializers import RishtaProfileSerializer, MessageProcessSerializer
from .AI_gents import extract_profile


class ProcessMessageView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        """
        Process a message and extract profile information
        """
        serializer = MessageProcessSerializer(data=request.data)
        if serializer.is_valid():
            raw_text = serializer.validated_data["content"]

            try:
                print("extracting profile")
                structured = extract_profile(raw_text)

                if "error" in structured:
                    return Response(
                        {"error": structured["error"]},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Validate if the extracted data contains meaningful information
                meaningful_fields = ['name', 'age', 'gender', 'location', 'education', 'job', 'phone']
                meaningful_data_count = sum(1 for field in meaningful_fields if structured.get(field) and structured.get(field) != 'N/A')
                
                # If less than 2 meaningful fields, consider it invalid
                if meaningful_data_count < 2:
                    return Response(
                        {"error": "Insufficient profile information extracted. Please provide more details."},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Ensure all fields are present with fallback values
                profile_data = {
                    "full_text": raw_text,
                    "gender": structured.get("gender"),
                    "name": structured.get("name"),
                    "age": structured.get("age"),
                    "marital_status": structured.get("marital_status"),
                    "height": structured.get("height"),
                    "caste": structured.get("caste"),
                    "education": structured.get("education"),
                    "job": structured.get("job"),
                    "location": structured.get("location"),
                    "sect": structured.get("sect"),
                    "family_info": structured.get("family_info"),
                    "requirements": structured.get("requirements"),
                    "phone": structured.get("phone"),
                }

                # Create the profile
                profile = RishtaProfile.objects.create(**profile_data)

                # Serialize the response
                profile_serializer = RishtaProfileSerializer(profile)

                return Response(
                    {"status": "success", "data": profile_serializer.data},
                    status=status.HTTP_201_CREATED,
                )

            except Exception as e:
                print(f"Error creating profile: {e}")
                return Response(
                    {"error": f"Processing failed: {str(e)}"},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RishtaProfileListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        """
        List all rishta profiles
        """
        profiles = RishtaProfile.objects.all().order_by("-created_at")
        serializer = RishtaProfileSerializer(profiles, many=True)
        return Response(serializer.data)


class RishtaProfileDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        """
        Retrieve a specific rishta profile
        """
        try:
            profile = RishtaProfile.objects.get(pk=pk)
            serializer = RishtaProfileSerializer(profile)
            return Response(serializer.data)
        except RishtaProfile.DoesNotExist:
            return Response(
                {"error": "Profile not found"}, status=status.HTTP_404_NOT_FOUND
            )


@api_view(["GET"])
def api_info(request):
    """
    API documentation and information
    """
    api_info = {
        "name": "Rishta Profile API",
        "version": "1.0.0",
        "description": "API for processing and managing rishta profiles",
        "endpoints": {
            "process_message": {
                "url": "/api/process/",
                "method": "POST",
                "description": "Process a message and extract profile information",
                "body": {
                    "content": "string (required) - The raw text content to process"
                },
            },
            "list_profiles": {
                "url": "/api/profiles/",
                "method": "GET",
                "description": "List all rishta profiles",
            },
            "profile_detail": {
                "url": "/api/profiles/{id}/",
                "method": "GET",
                "description": "Get details of a specific profile",
            },
        },
    }
    return JsonResponse(api_info)
