from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

# def home(request):
#     return render(request, "navbar.html")

# def classroom(request):
#     return render(request, "navbar.html")

# def about(request):
#     return render(request, "navbar.html")



def home(request):
    return render(request, "classroom/home.html")

def classroom(request):
    return render(request, "classroom/classroom.html")

def about(request):
    return render(request, "classroom/about.html")
