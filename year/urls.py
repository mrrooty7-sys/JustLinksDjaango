from django.urls import path 
from . import views

urlpatterns = [
    path('', views.year_write, name='year'),
    path('<int:year>/', views.show_year, name='show_year')
]
