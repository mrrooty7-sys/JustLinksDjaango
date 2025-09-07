from django.urls import path 
from .views import aboutpageview

urlpatterns = [
    path('', aboutpageview, name='about') 
]
