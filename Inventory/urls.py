from django.urls import path
from .views import inventory_management


urlpatterns = [
    path('', inventory_management, name='inventory'),
]
