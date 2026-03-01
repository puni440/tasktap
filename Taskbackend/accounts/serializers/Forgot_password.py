from rest_framework import serializers
from accounts.models import User

class ForgotPasswordSerialisers(serializers.Serializer):
    email = serializers.CharField()
        
    try :
        user = User.objects.get(email = email)
        
        print("This is ",user)
    except User.DoesNotExist:
        print("User does not exists error")