from django.contrib.auth.models import Group, User
from .models import Horoscope, Ornament
from rest_framework import serializers

class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'username', 'email', 'groups']

class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ['url', 'name']

class HoroscopeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Horoscope
        fields = ['horoscope_id', 'sign', 'today']

class OrnamentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ornament
        fields = ['name', 'desc', 'last_used', 'user']