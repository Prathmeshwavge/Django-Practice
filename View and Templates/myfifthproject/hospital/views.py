from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Hospital Management System")

def doctors(request):
    return HttpResponse("Doctor Details")

def patients(request):
    return HttpResponse("Patient Details")

def appointment(request):
    return HttpResponse("Appointment Details")

def pharmacy(request):
    return HttpResponse("Hospital Pharmacy")