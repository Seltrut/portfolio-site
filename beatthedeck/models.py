from django.db import models

# Create your models here.
SUIT_CHOICES = (
    ('HEARTS', 'Hearts'),
    ('DIAMONDS', 'Diamonds'),
    ('SPADES', 'Spades'),
    ('CLUBS', 'Clubs')
)

VALUE_CHOICES = (
    ('A', 'A'),
    ('2', '2'),
    ('3', '3'),
    ('4', '4'),
    ('5', '5'),
    ('6', '6'),
    ('7', '7'),
    ('8', '8'),
    ('9', '9'),
    ('10', '10'),
    ('J', 'J'),
    ('Q', 'Q'),
    ('K', 'K')
)

class Card(models.Model):
    card_id = models.AutoField(primary_key=True)
    value = models.CharField(max_length=2, choices=VALUE_CHOICES, null=False)
    suit = models.CharField(max_length=8, choices=SUIT_CHOICES, null=False)
    order_number = models.IntegerField(null=False, unique=True)