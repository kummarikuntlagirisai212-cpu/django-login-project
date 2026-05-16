from django.shortcuts import render, redirect
from .models import User

def register(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']

        User.objects.create(
            name=name,
            email=email,
            username=username,
            password=password
        )
        return redirect('login')

    return render(request, 'register.html')


def login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = User.objects.get(username=username, password=password)
            return render(request, 'home.html', {'user': user})
        except:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')