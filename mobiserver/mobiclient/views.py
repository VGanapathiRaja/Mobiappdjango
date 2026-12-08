from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Mobisignin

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

def Signin(request):
    if request.method == "POST":
        uname = request.POST.get('uname')
        uemail = request.POST.get('uemail')
        upassword = request.POST.get('upassword')
        print(uname,uemail,upassword)
        Mobisignin.objects.create(
            uname = uname,
            uemail = uemail,
            upassword = upassword
        )

        return redirect('home')
    
    return render(request, 'formparts/signform.html')

def Getsignin(request):
    siginData = Mobisignin.objects.all()
    print(siginData)
    return render(request, 'formparts/signform.html',{
        'usersiginDatas' : siginData
    })

# def Sigindelete(request,id):
#     deleteSigindat = Mobisignin.objects.delete(request=id)
#     return render(request,'formparts/signform.html',{"deletedata" : deleteSigindat})