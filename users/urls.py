from django.urls import path
from . import views

urlpatterns = [
    path('', views.getHome, name='getHome'),
    path('getregister/', views.getregister, name='getregister'),
    path('getlogin/', views.getlogin, name='getlogin'),
    path('getloginprocess/', views.getloginprocess, name='getloginprocess'),
    path('companyhome/', views.companyhome, name='companyhome'),
    path('getlogout/', views.getlogout, name='getlogout'),
]