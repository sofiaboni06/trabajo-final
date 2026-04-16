"""
URL configuration for survival_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

# En este módulo se configuran todas las rutas principales del proyecto Django.
# Se incluyen las rutas del panel de administración y las rutas de la API del juego.

# Esta lista contiene todos los patrones de URL principales del proyecto
urlpatterns = [
    # Esta ruta proporciona acceso al panel de administración de Django
    path('admin/', admin.site.urls),
    # Esta ruta incluye todas las rutas de la aplicación 'game' bajo el prefijo 'api/'
    # Por ejemplo: /api/usuarios/, /api/acciones/, /api/estados/, etc.
    path('api/', include('game.urls')),
]
