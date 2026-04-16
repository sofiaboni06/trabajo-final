from django.contrib import admin
from .models import Usuario, Accion, EstadoJugador

# En este módulo se registran los modelos en el panel de administración de Django.
# Permite que los administradores del sistema gestionen los usuarios, acciones y estados desde la interfaz web.

# Se registra el modelo Usuario para que aparezca en el panel de admin
@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    """
    Esta clase personaliza cómo se muestra el modelo Usuario en el panel de administración.
    Especifica qué campos se muestran en la lista y en el formulario de edición.
    """
    # Este atributo lista los campos que se mostrarán en la vista de lista de usuarios
    list_display = ['id', 'username', 'fecha_creacion']
    # Este atributo especifica los campos por los que se puede buscar
    search_fields = ['username']


# Se registra el modelo Accion para que aparezca en el panel de admin
@admin.register(Accion)
class AccionAdmin(admin.ModelAdmin):
    """
    Esta clase personaliza cómo se muestra el modelo Accion en el panel de administración.
    Permite crear y editar acciones disponibles en el juego.
    """
    # Este atributo lista los campos que se mostrarán en la vista de lista de acciones
    list_display = ['id', 'nombre', 'tipo', 'impacto_base']
    # Este atributo especifica los campos por los que se puede buscar
    search_fields = ['nombre']
    # Este atributo agrupa los campos por tipo en la vista de edición
    list_filter = ['tipo']


# Se registra el modelo EstadoJugador para que aparezca en el panel de admin
@admin.register(EstadoJugador)
class EstadoJugadorAdmin(admin.ModelAdmin):
    """
    Esta clase personaliza cómo se muestra el modelo EstadoJugador en el panel de administración.
    Permite monitorear y editar el estado de los jugadores.
    """
    # Este atributo lista los campos que se mostrarán en la vista de lista de estados
    list_display = ['id', 'usuario', 'vida', 'energia', 'recursos', 'dias_sobrevividos', 'vivo']
    # Este atributo especifica los campos por los que se puede buscar
    search_fields = ['usuario__username']
    # Este atributo agrupa los campos por estado vivo
    list_filter = ['vivo']
