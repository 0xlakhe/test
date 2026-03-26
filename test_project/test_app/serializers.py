from rest_framework import serializers
from .models import ClientProject


class ClientProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClientProject
        fields = ["id", "name", "description", "created_at", "is_completed"]
