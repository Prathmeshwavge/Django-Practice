from django.shortcuts import render
from .models import User

def home(request):
    message = ""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        User.objects.create(
            username=username,
            password=password
        )
        message = "Login Successful!"

    return render(request, "login.html", {"message": message})