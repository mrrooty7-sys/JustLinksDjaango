from django.shortcuts import render
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Введите имя в url запрос")

def hello_name(request, name):
    return HttpResponse(f"Привет {name}!")

