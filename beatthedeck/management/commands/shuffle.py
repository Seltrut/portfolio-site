from random import randrange
from beatthedeck.models import Card
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    
    def handle(self, *args, **options):
        self.shuffle()

    def shuffle(self):
        available_numbers = [i for i in range(0,52)]
        
        cards = Card.objects.all()
        for card in cards:
            order = available_numbers.pop(randrange(len(available_numbers)))
            card.order_number = order
        Card.objects.bulk_update(cards, ['order_number'])