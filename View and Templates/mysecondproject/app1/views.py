from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Django")

def about(request):
    return HttpResponse("This is About Page")

def contact(request):
    return HttpResponse("Contact Us")

def services(request):
    return HttpResponse("Our Services")

def student(request):
    return HttpResponse("Student Information")
