from django.db import models

# Create your models here.

## Horoscope models
class Horoscope(models.Model):
    horoscope_id = models.AutoField(primary_key=True)
    sign = models.CharField(max_length=20)
    today = models.CharField(max_length=1000)

    def __str__(self) -> str:
        return f'{self.sign}'

class HoroscopeHist(models.Model):
    horo_hist_id = models.IntegerField(primary_key=True)
    sign = models.CharField(max_length=20)
    date = models.DateField(auto_now_add=True)
    horoscope = models.CharField(max_length=1000)
    prompt = models.CharField(max_length=200, default='nothing')

    def __str__(self) -> str:
        return f'{self.sign}: {self.date}'
