from django.urls import path
from .views import Index,Home,About,Service,Contact
urlpatterns =[
    # path('',Index, name='index'),
    # path('', views.Index, name='index'),

    path('', Home, name='home'),
    path('about/',About,name='about'),
    path('service/',Service,name='service'),
    path('contact/',Contact,name='contact')
]