from django.urls import path
from core import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('register' , views.RegisterAPIView.as_view() , name = 'register'),
    path('login', TokenObtainPairView.as_view(), name='login'),
    path('refresh', TokenRefreshView.as_view(), name='refresh'),
    path('xarajat' , views.XarajatListCreateAPIView.as_view() , name = 'xarajat'),
    path('xarajat<int:pk>' , views.XarajatRetrieveUpdateDestroyAPIView.as_view() , name = 'xarajat'),
]