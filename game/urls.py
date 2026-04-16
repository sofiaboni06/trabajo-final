from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UsuarioViewSet, AccionViewSet, EstadoJugadorViewSet
from .auth import LoginView, RefreshTokenView

# En este módulo se configuran las rutas (URLs) para los endpoints de la API.
# Se utiliza un enrutador de Django REST Framework para registrar automáticamente
# todas las rutas asociadas con los conjuntos de vistas (ViewSets).

# Este enrutador se encarga de generar automáticamente las rutas para todas las vistas
router = DefaultRouter()

# Se registra el conjunto de vistas de Usuario con la ruta 'usuarios'
# Esto genera automáticamente rutas GET, POST, PUT, DELETE, etc.
router.register(r'usuarios', UsuarioViewSet)

# Se registra el conjunto de vistas de Acción con la ruta 'acciones'
# Las acciones son de solo lectura, por lo que solo tendrá GET
router.register(r'acciones', AccionViewSet)

# Se registra el conjunto de vistas de Estado del Jugador con la ruta 'estados'
# Esto incluye los métodos personalizados como ranking y ejecutar_accion
router.register(r'estados', EstadoJugadorViewSet)

# Esta lista contiene todos los patrones de URL que se utiliza en esta aplicación
urlpatterns = [
    # Se incluyen todas las rutas generadas por el enrutador
    path('', include(router.urls)),
    # Se añade el endpoint de login para obtener tokens JWT
    path('login/', LoginView.as_view(), name='login'),
    # Se añade el endpoint para refrescar tokens JWT
    path('token/refresh/', RefreshTokenView.as_view(), name='token_refresh'),
]
