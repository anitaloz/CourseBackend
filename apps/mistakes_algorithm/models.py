from django.db import models

from config import settings


class UserCode(models.Model):
    """Модель для хранения загруженного файла и параметров запроса"""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True)

    LANG_CHOICES = [
        ('python', 'Python'),
        ('java', 'Java'),
        ('js', 'JavaScript'),
    ]

    file = models.FileField(upload_to='user_codes/%Y/%m/%d/')
    language = models.CharField(max_length=20, choices=LANG_CHOICES)
    difficulty = models.IntegerField(default=1)
    task_count = models.IntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.language} code ({self.created_at})"


class GeneratedTask(models.Model):
    """Модель для хранения сгенерированных заданий"""

    # Связь с загруженным кодом: если удалим код, удалятся и задания
    parent_code = models.ForeignKey(UserCode, on_delete=models.CASCADE, related_name='tasks')

    description = models.TextField()  # Описание ошибки (что найти)
    full_snippet = models.TextField()  # Кусок кода вокруг ошибки для контекста
    broken_line = models.CharField(max_length=500)  # Испорченная строка
    correct_answer = models.CharField(max_length=500)  # Как должно быть на самом деле

    is_solved = models.BooleanField(default=False)  # Отметим, решил ли пользователь это задание
    user_response = models.CharField(max_length=500, null=True, blank=True)  # Что ввел пользователь

    def __str__(self):
        return f"Task for {self.parent_code.id} - {self.description[:30]}"