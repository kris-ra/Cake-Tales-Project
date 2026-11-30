from django.db import models

from django.contrib.auth.models import AbstractUser

class RoleChoices(models.TextChoices):
    ADMIN = 'Admin','Admin'
    USER = 'User','User'

class Profile(AbstractUser):
    role = models.CharField(max_length = 15,choices=RoleChoices.choices)
    
    def __str__(self):
        return self.username

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'


    