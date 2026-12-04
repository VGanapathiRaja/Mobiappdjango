from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Index(request):
    return HttpResponse("Hello world hii Mobi Bussines Appp ...!!!!")

def Home(request):
    return render(request, 'index.html') 

def About(request):
    return render(request, 'about.html')

def Service(request):
    return render(request, 'service.html')

def Contact(request):
    return render(request, 'contact.html')