from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Убираем ненужные поля
    first_name = None
    last_name = None
    date_joined = None
    last_login = None


    email = models.EmailField(unique=True)

    # Обязательные поля: username (логин), password, email
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username

