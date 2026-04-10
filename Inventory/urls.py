from django.urls import path
from .views import inventory_management


urlpatterns = [
    path('', inventory_management, name='inventory'),
    #path('notify/',send_alert,name='notify'),
]
