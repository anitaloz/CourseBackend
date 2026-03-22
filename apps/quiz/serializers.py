from rest_framework import serializers
from .models import QuizQuestion, Option

class QuizQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuizQuestion
        fields = ('id', 'category', 'question_text', 'difficulty')

class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = ('id', 'question', 'text', 'correct')