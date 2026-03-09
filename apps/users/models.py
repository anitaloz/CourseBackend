from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)

    # login в Room = username в Django
    # pass в Room = password (хэшируется автоматически)

    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username

