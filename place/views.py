from django.shortcuts import render
from django.http import HttpResponse

def profile(request):
    return HttpResponse("<h1>Это страница рабочего места</h1>")
# Create your views here.
