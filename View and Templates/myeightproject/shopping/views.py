from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Shopping Management System")

def products(request):
    return HttpResponse("Product Details")

def cart(request):
    return HttpResponse("Shopping Cart")

def orders(request):
    return HttpResponse("Order Details")

def payment(request):
    return HttpResponse("Payment Successful")