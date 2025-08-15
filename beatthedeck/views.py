from django.template import loader
from django.http import HttpResponse
from .forms import DifficultyForm
from .models import Card
from.serializers import CardSerializer
from rest_framework import permissions, viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
def beat_the_deck(request):
    daily_run_complete = request.COOKIES.get('seltrut.dev/beat_the_deck/daily_run_complete')

    print(f'daily run complete? {daily_run_complete}')
    if request.method == 'POST':
        form = DifficultyForm(request.POST)
        if form.is_valid():
            difficulty_level = int(form.cleaned_data['difficulty_level'])
            print(difficulty_level)
            dealt_cards = Card.objects.all().order_by('order_number')[:difficulty_level]
            template = loader.get_template('beat_the_deck.html')
            context = {'cards': dealt_cards}
            return HttpResponse(template.render(context, request))
    else:
        template = loader.get_template('difficulty_selection.html')
        form = DifficultyForm()
        context = {'form': form}
        return HttpResponse(template.render(context, request))

@api_view(['GET'])
def card_details(request, order_number):
    """
    Retrieve the info for a card with a certain order number
    """
    try:
        card = Card.objects.get(order_number=order_number)
    except Card.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = CardSerializer(card)
    return Response(serializer.data)


    # try:
    #     question = TriviaQuestion.objects.filter(sign=sign.capitalize()).first()
    # except TriviaQuestion.DoesNotExist:
    #     return Response(status=status.HTTP_404_NOT_FOUND)
    
    # if request.method == 'GET':
    #     serializer = TriviaQuestion(question)
    #     return Response(serializer.data)
    # elif request.method == 'PUT':
    #     serializer = TriviaQuestionSerializer(question, data=request.data)
    #     if serializer.is_valid():
    #         serializer.save()
    #         return Response(serializer.data)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    # elif request.method == 'DELETE':
    #     question.delete()
    #     return Response(status=status.HTTP_204_NO_CONTENT)