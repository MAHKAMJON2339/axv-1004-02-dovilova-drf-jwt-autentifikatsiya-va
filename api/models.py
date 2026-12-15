# Loyiha: DRF JWT Autentifikatsiya va Profil Boshqaruvi API
# Muallif: Dovilova Gulzoda Akrom qizi (1004-guruh, 10-sinf)
from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    title = models.CharField(max_length=160)
    bio = models.TextField(blank=True)
    github_username = models.CharField(max_length=80, blank=True)
    grade = models.PositiveSmallIntegerField(default=10)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="profiles_items")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"StudentProfile #{self.pk}"
