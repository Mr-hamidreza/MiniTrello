from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    languages = [
        ('farsi', 'Farsi'),
        ('english', 'English'),
    ]
    preferred_language = models.CharField(max_length=15, choices=languages, default='farsi')

    def __str__(self):
        return self.email or self.username
