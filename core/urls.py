from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('panel/', views.dashboard, name='dashboard'),
    path('servicios/', views.services, name='services'),
    path('acerca/', views.about, name='about'),
]
