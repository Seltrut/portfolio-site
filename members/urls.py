from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'groups', views.GroupViewSet)

urlpatterns = [
    path('', views.landing, name='landing'),
    path('inventory/', views.inventory, name='inventory'),
    path('inventory/details/<slug:slug>', views.listing, name='listing'),
    path('upload', views.upload_image, name='upload_image'),
    path('horoscope/', views.astro, name='astro'),
    path('mosaic/', views.mosaic, name='mosaic'),
    path('api/', include(router.urls)),
    path('api/horoscope', views.horoscope_list),
    path('api/horoscope/<str:sign>', views.horoscope_details)
]

admin.autodiscover()