# Loyiha: DRF JWT Autentifikatsiya va Foydalanuvchi Profili API
# Muallif: Dovilova Gulzoda Akrom qizi (1004-guruh, 10-sinf)

from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, ProfileMeView

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("auth/me/", ProfileMeView.as_view(), name="profile_me"),
]
