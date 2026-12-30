from django.contrib.auth import get_user_model
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from accounts.models import OTP
from accounts.serializers import RequestOTPSerializer, VerifyOTPSerializer

User = get_user_model()


class RequestOTPView(APIView):
    permission_classes = (AllowAny,)

    def post(self, request):
        serializer = RequestOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data['phone']

        user = User.objects.filter(phone=phone).first()
        if user is None:
            user = User.objects.create_user(phone=phone)

        OTP.objects.filter(user=user).delete()
        code = OTP.generate_otp()
        OTP.objects.create(user=user, code=code)
        return Response({'message': 'OTP sent successfully!', 'otp': code})


class VerifyOTPView(APIView):
    permission_classes = (AllowAny,)

    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data['phone']
        code = serializer.validated_data['code']

        otp = OTP.objects.filter(user__phone=phone, is_used=False).first()
        if otp is None:
            return Response({'error': 'OTP not found for this number'}, status=404)
        if otp.is_expired() or otp.code != code:
            return Response({'error': 'invalid or expired OTP'}, status=400)

        otp.is_used = True
        otp.save()
        user = otp.user
        user.is_verified = True
        user.save()

        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'OTP verified successfully',
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        })