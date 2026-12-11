from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserRegisterSerializer, UserAuthSerializer, UserConfirmSerializer
from .models import ConfirmCode
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from random import randint


# ===================== CBV (generics) =====================

class AuthorizationAPIView(generics.GenericAPIView):
    serializer_class = UserAuthSerializer

    def post(self, request, *args, **kwargs):
        # step 0: Validation
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # step 1: Receive data
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        # step 2: Authentication
        user = authenticate(username=username, password=password)  # user / None

        # step 3: Return key / Return error
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response(data={'key': token.key})
        return Response(status=status.HTTP_401_UNAUTHORIZED)


class RegistrationAPIView(generics.GenericAPIView):
    serializer_class = UserRegisterSerializer

    def post(self, request, *args, **kwargs):
        # step 0: Validation
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # step 1: Receive data
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        # step 2: Create user
        user = User.objects.create_user(
            username=username,
            password=password,
            is_active=False
        )

        # step 3: Create confirm code
        code = str(randint(100000, 999999))
        ConfirmCode.objects.create(user=user, code=code)

        # step 4: Return Response
        return Response(status=status.HTTP_201_CREATED,
                        data={'user_id': user.id, 'code': code})


class ConfirmAPIView(generics.GenericAPIView):
    serializer_class = UserConfirmSerializer

    def post(self, request, *args, **kwargs):
        # step 0: Validation
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # step 1: Receive data
        code = serializer.validated_data['code']

        # step 2: Receive confirm code
        confirm_code = ConfirmCode.objects.get(code=code)

        # step 3: Activate user
        user = confirm_code.user
        user.is_active = True
        user.save()

        # step 4: Delete confirm code
        confirm_code.delete()

        # step 5: Return Response
        return Response(status=status.HTTP_200_OK,
                        data={'user_id': user.id, 'is_active': user.is_active})



# ===================== FBV (старая версия) =====================

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from .serializers import UserRegisterSerializer, UserAuthSerializer, UserConfirmSerializer
# from .models import ConfirmCode
# from django.contrib.auth.models import User
# from django.contrib.auth import authenticate
# from rest_framework.authtoken.models import Token
# from random import randint
#
#
# @api_view(['POST'])
# def authorization_api_view(request):
#     # step 0: Validation
#     serializer = UserAuthSerializer(data=request.data)
#     serializer.is_valid(raise_exception=True)
#
#     # step 1: Receive data
#     username = serializer.validated_data['username']
#     password = serializer.validated_data['password']
#
#     # step 2: Authentication
#     user = authenticate(username=username, password=password)  # user / None
#
#     # step 3: Return key / Return error
#     if user:
#         token, created = Token.objects.get_or_create(user=user)
#         return Response(data={'key': token.key})
#     return Response(status=status.HTTP_401_UNAUTHORIZED)
#
#
# @api_view(['POST'])
# def registration_api_view(request):
#     # step 0: Validation
#     serializer = UserRegisterSerializer(data=request.data)
#     serializer.is_valid(raise_exception=True)
#
#     # step 1: Receive data
#     username = serializer.validated_data['username']
#     password = serializer.validated_data['password']
#
#     # step 2: Create user
#     user = User.objects.create_user(
#         username=username,
#         password=password,
#         is_active=False
#     )
#
#     # step 3: Create confirm code
#     code = str(randint(100000, 999999))
#     ConfirmCode.objects.create(user=user, code=code)
#
#     # step 4: Return Response
#     return Response(status=status.HTTP_201_CREATED,
#                     data={'user_id': user.id, 'code': code})
#
#
# @api_view(['POST'])
# def confirm_api_view(request):
#     # step 0: Validation
#     serializer = UserConfirmSerializer(data=request.data)
#     serializer.is_valid(raise_exception=True)
#
#     # step 1: Receive data
#     code = serializer.validated_data['code']
#
#     # step 2: Receive confirm code
#     confirm_code = ConfirmCode.objects.get(code=code)
#
#     # step 3: Activate user
#     user = confirm_code.user
#     user.is_active = True
#     user.save()
#
#     # step 4: Delete confirm code
#     confirm_code.delete()
#
#     # step 5: Return Response
#     return Response(status=status.HTTP_200_OK,
#                     data={'user_id': user.id, 'is_active': user.is_active})
