from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Welcome to my first Django web app 🚀")

def home(request):
    return render(request, 'webapp/index.html')