from django.urls import path 
from .views import homepageviev

urlpatterns = [
    path('', homepageviev, name='blog'),
]
