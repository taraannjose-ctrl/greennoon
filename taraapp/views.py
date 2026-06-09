from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def page1(request):
    return HttpResponse("This is page 1")

def food(request):
    return render(request,'food.html')
def login(request):
    return render(request,'login.html')
def regfood(request):
    return render(request,'regfood.html')

