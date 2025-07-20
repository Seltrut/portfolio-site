from django.db import models
from django.conf import settings

# Create your models here.
CATEGORY_CHOICES = (
    ('FILM', 'Film'),
    ('TV', 'TV'),
    ('MUSIC', 'Music'),
    ('BOARDGAMES', 'Board Games'),
    ('VIDEOGAMES', 'Video Games'),
    ('FOOD', 'Food'),
    ('HISTORY', 'History'),
    ('LANGUAGE', 'Language'),
    ('ECONOMICS', 'Economics'),
    ('ART', 'Art'),
    ('MATHEMATICS', 'Mathematics'),
    ('BOOKS', 'Books'),
    ('Comics', 'Comics'),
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

    def __str__(self):
        return self.name

class TriviaQuestion(models.Model):
    question_id = models.AutoField(primary_key=True)
    question_text = models.CharField(max_length=3000)
    answer = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, null=True)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='Easy')
    property = models.ForeignKey(Property, on_delete=models.SET_NULL, blank=True, null=True)
    submitter = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, on_delete=models.CASCADE, db_column='user')
    approved = models.BooleanField(default=False)

