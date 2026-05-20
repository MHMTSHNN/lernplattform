from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Extended user — öğrenci veya eğitmen olabilir."""

    class Role(models.TextChoices):
        STUDENT  = "student",  "Öğrenci"
        TEACHER  = "teacher",  "Eğitmen"
        ADMIN    = "admin",    "Admin"

    role  = models.CharField(max_length=10, choices=Role.choices, default=Role.STUDENT)
    bio   = models.TextField(blank=True)
    photo = models.ImageField(upload_to="avatars/", null=True, blank=True)

    def is_teacher(self):
        return self.role in (self.Role.TEACHER, self.Role.ADMIN)

    def __str__(self):
        return f"{self.username} ({self.role})"
