from rest_framework import serializers
from .models import UserSettings

class UserSettingsSerializer(serializers.ModelSerializer):
    # Если нужно вывести название языка вместо его ID
    #lang_name = serializers.ReadOnlyField(source='lang.name')

    class Meta:
        model = UserSettings
        fields = ['id', 'user','lang', 'lang_lvl', 'new_questions', 'max_rep_questions']
