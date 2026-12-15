# Loyiha: DRF JWT Autentifikatsiya va Profil Boshqaruvi API
# Muallif: Dovilova Gulzoda Akrom qizi (1004-guruh, 10-sinf)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentProfileViewSet, RegisterView

router = DefaultRouter()
router.register(r"profiles", StudentProfileViewSet, basename="profiles")

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="api-register"),
    path("", include(router.urls)),
]
