from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('beat_the_deck/', views.beat_the_deck, name='beat_the_deck'),
    path('api/card/<int:order_number>/', views.card_details, name='get_card_by_order'),
]

admin.autodiscover()