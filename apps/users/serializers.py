from rest_framework import serializers
from django.contrib.auth import get_user_model

from apps.langs.models import Lang
from apps.user_settings.models import UserSettings

User = get_user_model()

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )

        # user = models.OneToOneField(
        #     settings.AUTH_USER_MODEL,
        #     on_delete=models.CASCADE,
        #     related_name='settings'
        # )
        # lang = models.ForeignKey(
        #     Lang,
        #     on_delete=models.CASCADE,
        #     related_name='user_settings'
        # )
        # new_questions = models.IntegerField(default=10)
        # max_rep_questions = models.IntegerField(default=10)
        # lang_lvl = models.IntegerField(default=0)
        # создаём настройки для всех языков
        for lang in Lang.objects.all():
            UserSettings.objects.create(user=user, lang=lang)

        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email')


