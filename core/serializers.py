from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Quote

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(min_length=6)

    class Meta:
        model = User
        fields = ("username", "password")

    def create(self, validated_data):
        user = User.objects.create_user(username=validated_data["username"], password=validated_data["password"])
        return user

class QuoteSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.username")
    class Meta:
        model = Quote
        fields = ("id", "text", "author", "created_by", "created_at")
        read_only = ("id", "created_by", "created_at")
