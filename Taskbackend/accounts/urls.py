from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from accounts.views import (
    RegisterView,
    SendOTPView,
    VerifyOTPView,
    LoginView,
    SendEmailOTPView,
    VerifyEmailOTPView,
    ForgotPasswordView,
    ChangePasswordView,
    ResetPasswordView,
    UpgradeToPosterView
)


urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view()),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("send-phone-otp/", SendOTPView.as_view()),
    path("verify-phone-otp/", VerifyOTPView.as_view(), name="verifyPhoneOtp"),
    path("send-email-otp/", SendEmailOTPView.as_view()),
    path("verify-email-otp/", VerifyEmailOTPView.as_view(), name="verifyEmailOtp"),
    path("Forgot-password/", ForgotPasswordView.as_view()),
    path("reset-password/", ResetPasswordView.as_view()),
    path("change-password/", ChangePasswordView.as_view()),
    path("upgrade-to-poster/", UpgradeToPosterView.as_view(), name="upgrade-to-poster"),
]
