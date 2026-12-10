from django.urls import path
from .views import Index,Home,About,Service,Contact,Signin,Getsignin,Sigindelete,Signinupdate,Sampleupdate,sampledeletesigni,Teammeber,Teammate,Teamprofile
from . import views
urlpatterns =[
    # path('',Index, name='index'),
    # path('', views.Index, name='index'),

    path('', Home, name='home'),
    path('about/',About,name='about'),
    path('service/',Service,name='service'),
    path('contact/',Contact,name='contact'),
    # path('signform/', Signin, name='signform')
    path('signin/', Signin, name='signin'),
    path('gsdata/',Getsignin,name='gsdata'),
    path('usdata/<int:id>',Sampleupdate,name='usdata'),
    path('dsdata/<int:id>',sampledeletesigni,name='dsdata'),

    path('updatesdata/<int:id>',Signinupdate,name='updatesdata'),
    path('deletedata/<int:id>',Sigindelete, name='deletedata'),

    path('teampersion/', Teammeber, name='teampersion'),
    path('teamprofile/', Teamprofile, name='teamprofile'),

    path('teammate/', Teammate, name='teammate'),

    path('blog/', views.Boostpage, name='blog' )
]