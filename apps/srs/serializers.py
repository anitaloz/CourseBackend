from rest_framework import serializers
from .models import SRSTools
from django.utils import timezone
import calendar


class TimestampField(serializers.Field):
    """Преобразует datetime в timestamp (миллисекунды) и обратно"""

    def to_representation(self, value):
        """DateTime -> Long (миллисекунды) для ответа"""
        if value is None:
            return None
        # Конвертируем в миллисекунды с учетом временной зоны
        if timezone.is_aware(value):
            return int(calendar.timegm(value.utctimetuple()) * 1000)
        else:
            # Если наивный datetime, предполагаем UTC
            return int(calendar.timegm(value.timetuple()) * 1000)

    def to_internal_value(self, data):
        """Long (миллисекунды) -> DateTime для сохранения"""
        if data is None:
            return None
        from datetime import datetime
        # Конвертируем из миллисекунд в секунды и создаем datetime
        return datetime.fromtimestamp(data / 1000, tz=timezone.utc)


class SRSToolsSerializer(serializers.ModelSerializer):
    last_review_date = TimestampField()  # Переопределяем поле для конвертации

    class Meta:
        model = SRSTools
        fields = '__all__'
        read_only_fields = ('user',)