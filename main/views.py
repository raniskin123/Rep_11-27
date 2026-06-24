from django.shortcuts import render


def index(request):
    return render(request, 'index.html', {'dashboard': False})


def dashboard(request):
    return render(request, 'index.html', {'dashboard': True})
