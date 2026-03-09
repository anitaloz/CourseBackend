from django.contrib import admin

from apps.quiz.models import QuizQuestion, Option
admin.site.register(QuizQuestion)
admin.site.register(Option)