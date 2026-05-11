from django.urls import path
from .views import (
    PasswordResetRequestView,
    PasswordResetConfirmView,
    PasswordResetOTPRequestView,
    PasswordResetOTPConfirmView,
)

urlpatterns = [
    path('password-reset/', PasswordResetRequestView.as_view(), name='password_reset_request'),
    path('password-reset-confirm/', PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password-reset-otp/', PasswordResetOTPRequestView.as_view(), name='password_reset_otp_request'),
    path('password-reset-otp-confirm/', PasswordResetOTPConfirmView.as_view(), name='password_reset_otp_confirm'),
]