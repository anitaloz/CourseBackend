from django.db import models
from django.conf import settings

from apps.langs.models import Lang


class UserSettings(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='settings'
    )
    lang = models.ForeignKey(
        Lang,
        on_delete=models.CASCADE,
        related_name='user_settings'
    )
    new_questions = models.IntegerField(default=0)
    max_rep_questions = models.IntegerField(default=0)
    lang_lvl = models.IntegerField(default=0)

    def __str__(self):
        return f"Settings for {self.user.username}"
