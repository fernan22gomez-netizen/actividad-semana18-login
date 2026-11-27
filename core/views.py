from django.shortcuts import render
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'pages/home.html')


@login_required
def dashboard(request):
    return render(request, 'pages/dashboard.html')


@login_required
def services(request):
    return render(request, 'pages/protected.html', {'title': 'Servicios', 'label': 'SERVICIOS', 'description': 'Esta sección solo está disponible para usuarios autenticados.'})


@login_required
def about(request):
    return render(request, 'pages/protected.html', {'title': 'Acerca de', 'label': 'INFORMACIÓN', 'description': 'Contenido reservado para usuarios que iniciaron sesión.'})
