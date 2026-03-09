from rest_framework import serializers
from .models import QuizQuestion, Option

class QuizQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuizQuestion
        fields = ('id', 'lang', 'category', 'question_text', 'explanation', 'difficulty')

class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = ('id', 'question', 'text', 'correct')