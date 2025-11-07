from rest_framework import serializers
from .models import RishtaProfile


class RishtaProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = RishtaProfile
        fields = "__all__"
        read_only_fields = ("created_at",)


class MessageProcessSerializer(serializers.Serializer):
    content = serializers.CharField(
        max_length=10000, help_text="The raw text content to process"
    )
