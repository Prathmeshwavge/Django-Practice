from django.shortcuts import render

from django.http import HttpResponse



# Create your views here.
def addition(request):
    a = 10 
    b = 10
    return HttpResponse (a+b)