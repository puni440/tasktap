from rest_framework import serializers
from accounts.models import User
from accounts.utils.role_assignment import assign_default_worker_role
from rest_framework.validators import UniqueValidator



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    username = serializers.CharField(
        validators=[
            UniqueValidator(queryset=User.objects.all(), message="This User already registered") 
        ]
    )
    phone_number = serializers.CharField(
        validators=[
            UniqueValidator(
                queryset=User.objects.all(),
                message="This phone number is already registered",
            )
        ]
    )
    email = serializers.CharField(
        validators=[
            UniqueValidator(
                queryset=User.objects.all(), message="This Email is already registered"
            )
        ]
    )

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "password",
            "phone_number",
            "email",
            "first_name",
            "last_name",
        )
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            phone_number=validated_data["phone_number"],
            password=validated_data["password"],
            first_name=validated_data["first_name"],
            last_name=validated_data["last_name"],
        )
        assign_default_worker_role(user)

        return user
    
