from django.db import models
from apps.langs.models import Lang
from apps.categories.models import Category

class QuizQuestion(models.Model):
    lang = models.ForeignKey(
        Lang,
        on_delete=models.CASCADE,
        related_name='questions'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='questions'
    )
    question_text = models.TextField()
    explanation = models.TextField()
    difficulty = models.IntegerField()

    def __str__(self):
        return f"{self.question_text[:40]}..."

class Option(models.Model):
    question = models.ForeignKey(
        QuizQuestion,
        on_delete=models.CASCADE,
        related_name='options'
    )
    text = models.CharField(max_length=500)
    correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.text[:40]}..."