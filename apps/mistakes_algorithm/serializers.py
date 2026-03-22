from rest_framework import serializers
from .models import UserCode, GeneratedTask
from .logic import generate_tasks  # Импортируем вашу функцию с регулярками
from ..user_settings.models import UserSettings


class GeneratedTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneratedTask
        fields = ['id', 'description', 'full_snippet', 'broken_line', 'correct_answer']


class UserCodeSerializer(serializers.ModelSerializer):
    tasks = GeneratedTaskSerializer(many=True, read_only=True)
    language = serializers.CharField(write_only=True)
    task_count = serializers.IntegerField(write_only=True, default=5)

    class Meta:
        model = UserCode
        fields = ['file', 'language', 'task_count', 'tasks']

    # serializers.py
    def create(self, validated_data):
        user = self.context['request'].user
        file_obj = validated_data.get('file')

        # 1. Читаем содержимое прямо из объекта в памяти
        try:
            code_content = file_obj.read().decode('utf-8')
            file_obj.seek(0)  # Сбрасываем указатель, чтобы Django сохранил файл потом
        except Exception as e:
            code_content = ""
            print(f"Ошибка чтения: {e}")

        # Получаем настройки
        user_settings = UserSettings.objects.filter(user=user).first()
        difficulty = user_settings.lang_lvl if user_settings else 1

        lang = validated_data.get('language', 'python')
        count = validated_data.get('task_count', 5)

        # 2. Создаем запись в БД
        user_code = UserCode.objects.create(
            user=user,
            file=file_obj,
            language=lang,
            difficulty=difficulty,
            task_count=count
        )

        # 3. Генерируем задачи
        if code_content:
            tasks_data = generate_tasks(code_content, lang, count)
            for t in tasks_data:
                GeneratedTask.objects.create(
                    parent_code=user_code,
                    description=t['description'],
                    full_snippet=t['full_code_snippet'],
                    broken_line=t['broken_line'],
                    correct_answer=t['correct_answer']
                )

        return user_code