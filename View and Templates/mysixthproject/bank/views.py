from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Bank Management System")

def account(request):
    return HttpResponse("Account Details")

def deposit(request):
    return HttpResponse("Deposit Amount")

def withdraw(request):
    return HttpResponse("Withdraw Amount")

def balance(request):
    return HttpResponse("Account Balance")