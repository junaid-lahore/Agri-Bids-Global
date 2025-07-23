from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from .serializers import SignupSerializer
from .models import User
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer
class SignupViewSet(viewsets.ViewSet):
    def create(self, request):
        
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            user_instance = serializer.save()
            return Response({
                "message": "User created successfully",
                "user": {
                    "email": user_instance.email,
                    "name": user_instance.name
                }
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
