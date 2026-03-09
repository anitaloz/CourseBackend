from rest_framework import serializers
from .models import Lang

class LangSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lang
        fields = ('id', 'name')
