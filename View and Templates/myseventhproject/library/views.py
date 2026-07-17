from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Library Management System")

def books(request):
    return HttpResponse("Book Details")

def members(request):
    return HttpResponse("Member Details")

def issue(request):
    return HttpResponse("Book Issue")

def returns(request):
    return HttpResponse("Book Return")