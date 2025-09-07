from django.shortcuts import render
from django.http import HttpResponse


def aboutpageview(request):
    return HttpResponse('О проекте | <a href="blog/">Инфв</a><br><p>Привет привет</p><br><a href="hello/">Имена</a>')