from users.apps import UsersConfig
from .views import CustomUserUpdateAPIView
from django.urls import path

app_name = UsersConfig.name

urlpatterns = [
    path('user/update/<int:pk>/', CustomUserUpdateAPIView.as_view(), name='user_update'),
              ]