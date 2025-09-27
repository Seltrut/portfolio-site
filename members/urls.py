from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from . import views

router = routers.DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'groups', views.GroupViewSet)


urlpatterns = [
    path('', views.landing, name='landing'),
    path('thankyou/', views.contact_thankyou, name='contact_thankyou'),
    path('inventory/', views.inventory, name='inventory'),
    path('inventory/details/<slug:slug>', views.listing, name='listing'),
    path('mosaic/', views.upload_image, name='mosaic_maker'),
    path('horoscope/', views.astro, name='horoscope'),
    path('api/', include(router.urls), name='api'),
    path('api/horoscope', views.horoscope_list),
    path('api/horoscope/<str:sign>', views.horoscope_details),
    path('api/ornaments/<str:username>', views.ornament_list),
    path('api/ornaments/<int:id>', views.ornament_details),
]

admin.autodiscover()