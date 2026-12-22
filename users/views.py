from rest_framework import generics
from .models import CustomUser
from .serializer import CustomUserSerializers

class CustomUserUpdateAPIView(generics.UpdateAPIView):
    serializer_class = CustomUserSerializers
    queryset = CustomUser.objects.all()

