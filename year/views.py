from django.shortcuts import render

from django.http import HttpResponse

def year_write(request):
    return HttpResponse("Введите год в url")

def show_year(request, year):
    return HttpResponse(f"Сейчас {year} год!")
