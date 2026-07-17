from django.shortcuts import render

def signup(request):

    if request.GET:

        name = request.GET['name']
        email = request.GET['email']
        username = request.GET['username']
        password = request.GET['password']

        print(name)
        print(email)
        print(username)
        print(password)

    return render(request, "signup.html")