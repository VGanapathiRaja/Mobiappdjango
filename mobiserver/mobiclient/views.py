from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Index(request):
    return HttpResponse("Hello world hii Mobi Bussines Appp ...!!!!")

def Home(request):
    return render(request, 'index.html')