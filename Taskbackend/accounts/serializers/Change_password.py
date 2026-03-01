from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password


class ChangePasswordSerialisers(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)

    def validate_old_password(self, value):
        user = self.context["request"].user

        if not user.check_password(value):
            raise serializers.ValidationError("Old password is incorrect")
        return value

    def validate(self, data):
        if data["new_password"] == data["old_password"]:
            return serializers.ValidationError(
                "New password should not be same as old password"
            )
        validate_password(data["new_password"])
        return data
