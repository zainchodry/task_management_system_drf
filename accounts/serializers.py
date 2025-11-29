from rest_framework import serializers
from django.contrib.auth import get_user_model, password_validation

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(required=True, write_only=True)
    confirm_password = serializers.CharField(required=True, write_only=True)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password', 'confirm_password', 'is_active', 'is_staff', 'date_joined']

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')
        confirm_password = data.get('confirm_password')

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email is already in use.")
        
        if password != confirm_password:
            raise serializers.ValidationError("Passwords do not match.")
        
        if len(password) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters long.")
        
        if not email.endswith('@gmail.com'):
            raise serializers.ValidationError("Email must be from the domain 'gmail.com'.")
        
        return data
    
    def create(self, validated_data):  # Changed from **validated_data to validated_data
        validated_data.pop('confirm_password')
        user = User.objects.create_user(**validated_data)
        return user
    
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', 'phone', 'bio', 'is_active', 'is_staff', 'date_joined']

class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)

    def validate(self, data):
        user = self.context['request'].user

        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "New passwords do not match."})

        return data

    def validate_new_password(self, value):
        password_validation.validate_password(value)
        return value