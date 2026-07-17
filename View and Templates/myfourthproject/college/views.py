from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to College Management System")

def students(request):
    return HttpResponse("Student Details")

def teachers(request):
    return HttpResponse("Teacher Details")

def courses(request):
    return HttpResponse("Course Information")

def library(request):
    return HttpResponse("College Library")