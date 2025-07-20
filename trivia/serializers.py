from .models import TriviaQuestion, Property
from rest_framework import serializers

class TriviaQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TriviaQuestion
        fields = ['question_id', 'question_text', 'answer', 'category', 'difficulty', 'property', 'submitter', 'approved']

# class PropertySerializer()