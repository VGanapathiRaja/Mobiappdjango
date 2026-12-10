from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,JsonResponse
from .models import Mobisignin,Teammates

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

        if not uname or not uemail or not upassword:
            return JsonResponse({
                'status': 'error',
                'message': 'All fields are required'
            })

        if len(upassword) < 8:
            return JsonResponse({
                'status': 'error',
                'message': 'Password must contain at least 8 characters'
            })

        return JsonResponse({
            'status': 'success',
            'message': 'Registration completed successfully!'
        })


    return render(request, 'formparts/signform.html')

def Getsignin(request):
    siginData = Mobisignin.objects.all()
    print(siginData)
    return render(request, 'formparts/sigindatas.html',{
        'usersiginDatas' : siginData
    })

def Signinupdate(request,id):
    updatesigindata = get_object_or_404(Mobisignin,id=id)
    if request.method == "POST":
        updatesigindata.uname = request.POST.get('uname')
        updatesigindata.uemail = request.POST.get('uemail')
        updatesigindata.upassword = request.POST.get('upassword')

        updatesigindata.save()
        
        return redirect('gsdata')
        
    return render(request,'formparts/signupdate.html',{'updatedata':updatesigindata})



def Sampleupdate(request,id):
    siginupdatedatasssss = get_object_or_404(Mobisignin,id=id)
    if request.method == 'POST':
       siginupdatedatasssss.uname = request.POST.get('uname')
       siginupdatedatasssss.uemail = request.POST.get('uemail')
       siginupdatedatasssss.upassword = request.POST.get('upassword')

       siginupdatedatasssss.save()

       return redirect('gsdata')

    return render(request,'formparts/sampleupdateform.html',{
        'updatedata': siginupdatedatasssss
    })

def sampledeletesigni(request,id):
    sampledalete = get_object_or_404(Mobisignin,id=id)
    sampledalete.delete()
    return redirect('gsdata')

def Sigindelete(request,id):
    deleteSigindat = get_object_or_404(Mobisignin,id=id)
    deleteSigindat.delete()
    return redirect('gsdata')


def Teammeber(request):
    if request.method == "POST":
       uname = request.POST.get('uname')
       uemail = request.POST.get('uemail')
       umobile = request.POST.get('umobile')
       upassword = request.POST.get('upassword')
    #  uprofile = request.POST.get('uprofile')
       uprofile = request.FILES.get('uprofile')

       Teammates.objects.create(
           uname = uname,
           uemail = uemail,
           umobile = umobile,
           upassword = upassword,
           uprofile = uprofile
       )

    #    return redirect('home')
       return redirect('teamprofile')

    return render(request,'formparts/teammembers.html')

def Teamprofile(request):
    Profiles = Teammates.objects.all();
    print(Profiles)
    return render(request,'formparts/teamprofile.html',{'Teamprofile' : Profiles})

def Teammate(request):
    return render(request,'formparts/teammates.html')

def Boostpage(request):
    return render(request,'blog.html')

