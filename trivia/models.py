from django.db import models

# Create your models here.
class Item(models.Model):
    title = models.CharField(max_length=255)
    desc = models.CharField(max_length=1000)
    price = models.DecimalField(null=False, decimal_places=2, max_digits=6)
    slug = models.SlugField(default='', null=False)

    def __str__(self):
        return f'{self.title}: ${self.price}'
    
class HoroscopeHist(models.Model):
    horo_hist_id = models.IntegerField(primary_key=True)
    sign = models.CharField(max_length=20)
    date = models.DateField(auto_now_add=True)
    horoscope = models.CharField(max_length=1000)
    prompt = models.CharField(max_length=200, default='nothing')

CATEGORY_CHOICES = (
    ('FILM', 'Film'),
    ('MUSIC', 'Music'),
    ('BOARDGAMES', 'Board Games'),
    ('VIDEOGAMES', 'Video Games'),
    ('FOOD', 'Food'),
    ('HISTORY', 'History'),
    ('LANGUAGE', 'Language'),
    ('ECONOMICS', 'Economics'),
)
    
class TriviaQuestion(models.Model):
    question_id = models.IntegerField(primary_key=True)
    question_text = models.CharField(max_length=3000)
    answer = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, null=True)
