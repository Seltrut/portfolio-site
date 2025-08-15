from django.shortcuts import render
from rest_framework import permissions, viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import TriviaQuestion
from .serializers import TriviaQuestionSerializer


@api_view(['GET', 'POST'])
def trivia_question_list(request):
    """
    List all Trivia questions
    """
    if request.method == 'GET':
        questions = TriviaQuestion.objects.all()
        serializer = TriviaQuestionSerializer(questions, many=True)
        return Response(serializer.data)
    if request.method == 'POST':
        ##TODO
        pass

@api_view(['GET', 'PUT', 'DELETE'])
def trivia_question_details(request, sign):
    """
    View, update, and delete data for an individual trivia questions
    """
    try:
        question = TriviaQuestion.objects.filter(sign=sign.capitalize()).first()
    except TriviaQuestion.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = TriviaQuestionSerializer(question)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = TriviaQuestionSerializer(question, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        question.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)




# Create your views here.
