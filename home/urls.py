from django.contrib import admin
from django.urls import include, path
from home import views

urlpatterns = [
    path('', views.home, name='home'),
    path('loginuser/', views.loginuser, name='loginuser'),
    path('logoutuser/', views.logoutuser, name='logoutuser'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('register/', views.register, name='register'),
    
    path('add_subscription/', views.add_subscription, name='add_subscription'),
    path('delete_subscription/<int:subscription_id>/', views.delete_subscription, name='delete_subscription'),
]