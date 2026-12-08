from django.urls import path
from .views import Index,Home,About,Service,Contact,Signin,Getsignin
urlpatterns =[
    # path('',Index, name='index'),
    # path('', views.Index, name='index'),

    path('', Home, name='home'),
    path('about/',About,name='about'),
    path('service/',Service,name='service'),
    path('contact/',Contact,name='contact'),
    # path('signform/', Signin, name='signform')
    path('signin/', Signin, name='signin'),
    path('gsdata/',Getsignin,name='gsdata')
]