from rest_framework import serializers
from django.contrib.auth import authenticate
from accounts.models import User


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField(write_only=True)
    def validate(self, data):
        phone = data.get("phone_number")
        password = data.get("password")
        print("\n\n\n Validating LoginSerializer with phone:", phone)
        print("\n\n\n Validating LoginSerializer with password:", password)

        try:
            user = User.objects.get(phone_number=phone)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid credentials user not found")

        if not user.check_password(password):
            raise serializers.ValidationError("Invalid credentials incorrect password")

        if user.is_blocked:
            raise serializers.ValidationError("Account is blocked")

        if not user.is_phone_verified:
            raise serializers.ValidationError("Phone number not verified")

        data["user"] = user
        return data
