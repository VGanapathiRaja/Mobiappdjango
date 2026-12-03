from django.urls import path
from .views import Index,Home
urlpatterns =[
    path('',Index, name='index'),
    # path('', views.Index, name='index'),

    path('home/', Home, name='home')
]