from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Board, List, Task
from django.core.validators import RegexValidator

class BoardSerializer(serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(read_only=True)
    color = serializers.CharField(
        max_length=7,
        validators=[RegexValidator(
            regex=r'^#[0-9a-fA-F]{6}$',
            message='Color must be a 7-character hex string, e.g. "#1a2B3c".'
        )])

    class Meta:
        model = Board
        fields = [
            "id",
            "title",
            "description",
            "owner",
            "is_private",
            "color",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]