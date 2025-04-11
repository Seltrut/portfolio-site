from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('members/', views.members, name='members'),
    path('members/details/<slug:slug>', views.details, name='details'),
    path('inventory/', views.inventory, name='inventory'),
    path('inventory/details/<slug:slug>', views.listing, name='listing'),
    path('upload', views.upload_image, name='upload_image'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('horoscope/', views.astro, name='astro'),
    path('mosaic/', views.mosaic, name='mosaic')
]

admin.autodiscover()