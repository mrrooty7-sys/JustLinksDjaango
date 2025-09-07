from django.shortcuts import render
from django.http import HttpResponse
# from django.shortcuts import redirect

def homepageviev(request):
    return HttpResponse('Моя телега: <a href="/">Тыкни сюда</a><br>Привет, лол. <h1> Первый лвл</h1>')

