from django.db import models
from django.conf import settings
from apps.quiz.models import QuizQuestion

class SRSTools(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='srs_records'
    )
    question = models.ForeignKey(
        QuizQuestion,
        on_delete=models.CASCADE,
        related_name='srs_records'
    )

    ef = models.FloatField(default=2.5)  # ease factor
    repetition_count = models.IntegerField(default=1)
    interval = models.IntegerField(default=1)

    last_review_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"SRS for {self.user.username} / Q{self.question.id}"
