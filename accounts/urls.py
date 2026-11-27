from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('ingresar/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('salir/', auth_views.LogoutView.as_view(), name='logout'),
    path('crear/', views.register, name='register'),
]
