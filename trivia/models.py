from django.db import models
from django.conf import settings

# Create your models here.
CATEGORY_CHOICES = (
    ('FILM', 'Film'),
    ('MUSIC', 'Music'),
    ('BOARDGAMES', 'Board Games'),
    ('VIDEOGAMES', 'Video Games'),
    ('FOOD', 'Food'),
    ('HISTORY', 'History'),
    ('LANGUAGE', 'Language'),
    ('ECONOMICS', 'Economics'),
    ('ART', 'ART'),
    ('GENERAL', 'General')
)

DIFFICULTY_CHOICES = (
    ('EASY', 'Easy'),
    ('MEDIUM', 'Medium'),
    ('HARD', 'Hard'),
    ('ENIGMA', 'Enigma')
)

class Property(models.Model):
    property_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)

class TriviaQuestion(models.Model):
    question_id = models.AutoField(primary_key=True)
    question_text = models.CharField(max_length=3000)
    answer = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, null=True)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='Easy')
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    submitter = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, on_delete=models.CASCADE, db_column='user')

