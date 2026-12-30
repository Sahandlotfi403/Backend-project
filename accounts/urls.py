from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from accounts.views import RequestOTPView, VerifyOTPView
urlpatterns = [
 path('request-otp/', RequestOTPView.as_view()),
 path('verify-otp/', VerifyOTPView.as_view(), name = 'token_obtain_pair'),
 path('token/', TokenObtainPairView.as_view(), name = 'token_obtain_pair'),
 path('token/refresh/', TokenRefreshView.as_view(), name = 'token_refresh'),
]