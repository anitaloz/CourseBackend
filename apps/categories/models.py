from django.db import models
from apps.langs.models import Lang

class Category(models.Model):
    name = models.CharField(max_length=255)
    lang = models.ForeignKey(
        Lang,
        on_delete=models.CASCADE,
        related_name='categories'
    )

    def __str__(self):
        return self.name
