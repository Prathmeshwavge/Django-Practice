from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Employee Management System")

def employee(request):
    return HttpResponse("Employee Details")

def salary(request):
    return HttpResponse("Employee Salary")

def department(request):
    return HttpResponse("Employee Department")

def attendance(request):
    return HttpResponse("Employee Attendance")