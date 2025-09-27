import json
from django.template import loader
from django.http import HttpResponse
from .forms import DifficultyForm
from .models import Card
from .serializers import CardSerializer
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from datetime import datetime, time, timezone
from .constants import DIFFICULTY, BTD_COOKIE_NAME


def beat_the_deck(request):
    '''
    Display beat the deck game.
    If user has not chosen a difficulty today, display the difficulty selection screen.
    Otherwise display the board screen with the users current gamestate reflected.
    '''
    try:
        order_nums = json.loads(request.COOKIES.get(BTD_COOKIE_NAME))
        daily_run_difficulty = len(order_nums)
    except ValueError:
        daily_run_difficulty = None
    except TypeError:
        daily_run_difficulty = None
    except json.JSONDecodeError:
        daily_run_difficulty = None

    if daily_run_difficulty is not None:
        return saved_game(request, order_nums)
    elif request.method == 'POST':
        form = DifficultyForm(request.POST)
        if form.is_valid():
            return new_game(form, request)
        else:
            return difficulty_form(request, True)
    else:
        return difficulty_form(request, False)
    
def new_game(form, request):
    '''Returns an HTTP response for a new game of beat the deck with the selected difficulty level'''
    difficulty_level = int(form.cleaned_data[DIFFICULTY])
    dealt_cards = Card.objects.all().order_by('order_number')[:difficulty_level]
    template = loader.get_template('beat_the_deck.html')
    context = {
        'cards': dealt_cards
    }
    response = HttpResponse(template.render(context, request))
    # response.set_cookie(key=BTD_COOKIE_NAME, value=str(difficulty_level), expires=datetime.combine(datetime.now(timezone.utc).today(), time.max), path='/')
    return response

def difficulty_form(request, has_errors: bool):
    '''
    Returns an HTTP response displaying the form for difficulty selection
    '''
    template = loader.get_template('difficulty_selection.html')
    form = DifficultyForm()
    context = {
        'form': form,
        'error': '',
    }
    if has_errors:
        context['error'] = 'Something went wrong, please try again'
    
    return HttpResponse(template.render(context, request))

def saved_game(request, order_nums):
    '''
    Returns an HTTP response containing the users in progress game
    '''
    dealt_cards = Card.objects.filter(order_number__in=order_nums)
    sorted_cards = sorted(dealt_cards, key=lambda obj: order_nums.index(obj.order_number))
    template = loader.get_template('beat_the_deck.html')
    context = { 
        'cards': sorted_cards
    }
    response = HttpResponse(template.render(context, request))
    return response

@api_view(['GET'])
def card_details(request, order_number):
    '''
    Retrieve the info for a card with a certain order number
    '''
    try:
        card = Card.objects.get(order_number=order_number)
    except Card.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = CardSerializer(card)
    return Response(serializer.data)