from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello, world! This is the Home page of the Django project.")
    return render(request, 'index.html');

def about(request):
    return HttpResponse("Hello, world! This is the About page of the Django project.")

def contact(request):
    return HttpResponse("Hello, world! This is the Contact page of the Django project.")