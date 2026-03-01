from django.contrib.auth.hashers import make_password
from rest_framework.generics import CreateAPIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from accounts.models import User
from accounts.utils.otp_utils import (
    create_and_store_otp,
    can_resend_otp,
    create_email_otp,
)
from accounts.serializers.register import RegisterSerializer
from accounts.serializers.Login import LoginSerializer
from accounts.utils.sms_service import send_sms
from accounts.utils.otp_utils import verify_otp
from accounts.models import UserRole ,Role
from accounts.utils.email_service import send_email_otp
from accounts.serializers.Change_password import ChangePasswordSerialisers
from accounts.serializers.Forgot_password import ForgotPasswordSerialisers



class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]

        # JWT tokens
        refresh = RefreshToken.for_user(user)

        # Get roles
        roles = list(
            UserRole.objects.filter(user=user).values_list("role__name", flat=True)
        )
        print("user role ",roles)

        return Response(
            {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "user": {
                    "id": str(user.id),
                    "username": user.username,
                    "phone_number": user.phone_number,
                    "roles": roles,
                },
            },
            status=status.HTTP_200_OK,
        )


class SendOTPView(APIView):
    def post(self, request):
        phone = request.data.get("phone_number")
        purpose = request.data.get("purpose", "PHONE_VERIFY")

        if not phone:
            return Response({"phone_number": "Required"}, status=400)

        try:
            user = User.objects.get(phone_number=phone)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        allowed, wait = can_resend_otp(user, purpose)
        if not allowed:
            return Response(
                {"error": f"Please wait {wait} seconds before resending OTP"},
                status=400,
            )

        otp = create_and_store_otp(user, phone, purpose)
        send_sms(phone, f"Your OTP is {otp}. Valid for 1 minutes.")

        return Response({"message": "OTP sent successfully", "otp": otp})


class VerifyOTPView(APIView):
    def post(self, request):
        phone = request.data.get("phone_number")
        otp = request.data.get("otp")
        purpose = request.data.get("purpose", "PHONE_VERIFY")

        if not phone or not otp:
            return Response({"error": "phone_number and otp are required"}, status=400)
        try:
            user = User.objects.get(phone_number=phone)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        success, message = verify_otp(user, otp, purpose)

        if not success:
            return Response({"error": message}, status=400)

        # If purpose is phone verification, update user
        if purpose == "PHONE_VERIFY":
            user.is_phone_verified = True
            user.save()

        return Response({"message": "OTP verified successfully"})


class SendEmailOTPView(APIView):
    def post(self, request):

        email = request.data.get("email")
        purpose = request.data.get("purpose")
        print(email, purpose)
        if not email:
            return Response(
                {"error": "Email required"}, status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {"error": "User not found"}, status=status.HTTP_400_BAD_REQUEST
            )

        otp = create_email_otp(user, email, purpose)
        send_email_otp(email, otp)

        return Response({"message": "Email OTP sent"})


class VerifyEmailOTPView(APIView):
    def post(self, request):
        email = request.data.get("email")
        otp = request.data.get("otp")
        purpose = request.data.get("purpose")
        print(email, otp, purpose)

        if not email or not otp:
            return Response(
                {"error": "Email and OTP required"}, status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {"error": "User not found"}, status=status.HTTP_400_BAD_REQUEST4
            )

        success, message = verify_otp(user, otp, purpose)
        print(message)
        if not success:
            return Response({"error": message}, status=status.HTTP_400_BAD_REQUEST)

        user.is_phone_verified = True
        user.save()

        return Response({"message": "Email verified successfully"})


class ForgotPasswordView(APIView):
    def post(self, request):
        serialiser = ForgotPasswordSerialisers(data = request.data)
        
        print("hello")
        
        return Response("Got it")


class ResetPasswordView(APIView):

    def patch(self, request):
        email = request.data.get("email")
        phone = request.data.get("phone")
        purpose = request.data.get("purpose")
        otp = request.data.get("otp")
        password = request.data.get("password")

        if not otp or (not email and not phone):
            return Response("Required otp and phone/email")

        success, message = verify_otp(email, otp, purpose)

        if not success:
            return Response({"error": message}, status=400)

        if email:
            user = User.objects.filter(email=email)
            if not user:
                return Response("user not found")
            user.password = make_password(password)
            user.save()
        if phone:
            user = User.objects.filter(phone=phone)
            if not user:
                return Response("user not found")
            user.password = make_password(password)
            user.save()

        return Response({"message": "Password has been changed successfully.."})


class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request):

        serialiser = ChangePasswordSerialisers(
            data=request.data, context={"request": request}
        )

        if serialiser.is_valid():
            user = request.user
            user.set_password(serialiser.validated_data["new_password"])
            user.save()

            return Response(
                {"message": "Password Changes Successfully"}, status=status.HTTP_200_OK
            )
        return Response(
            {"error": serialiser.errors}, status=status.HTTP_400_BAD_REQUEST
        )
        

class UpgradeToPosterView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        print("\n ", type(user))
        
        print("UpgradeToPosterView called for user:", user)
        try:
            poster_role = Role.objects.get(name="POSTER")
        except Role.DoesNotExist:
            return Response(
                {"error": "POSTER role not configured."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
            

        # Check if already poster
        if UserRole.objects.filter(user=user, role=poster_role).exists():
            return Response(
                {"message": "User is already a POSTER"},
                status=status.HTTP_200_OK,
            )

        # Assign role
        UserRole.objects.create(user=user, role=poster_role)

        return Response(
            {
                "message": "Successfully upgraded to POSTER",
                "role": "POSTER"
            },
            status=status.HTTP_200_OK,
        )

