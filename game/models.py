from django.db import models
from django.contrib.auth.models import User

# En este módulo se definen los modelos de la base de datos para el juego de supervivencia.
# Los modelos representan las tres tablas principales del sistema: Usuario, Acción y Estado del Jugador.

class Usuario(models.Model):
    """
    Este modelo representa a un usuario del sistema.
    Se utiliza para autenticar y gestionar los datos básicos del jugador.
    """
    # Este campo almacena el nombre de usuario único para el sistema
    username = models.CharField(max_length=100, unique=True)
    # Este campo almacena la contraseña del usuario de forma segura
    password = models.CharField(max_length=255)
    # Este campo registra la fecha de creación del usuario
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Este método devuelve el nombre de usuario para visualización"""
        return self.username


class Accion(models.Model):
    """
    Este modelo representa las acciones que un jugador puede ejecutar durante el juego.
    Cada acción tiene un impacto base que afecta los atributos del jugador.
    """
    # Este campo almacena el nombre descriptivo de la acción
    nombre = models.CharField(max_length=100)
    # Este campo almacena la descripción de lo que hace la acción
    descripcion = models.TextField()
    # Este campo almacena el impacto base en la vida del jugador
    impacto_base = models.IntegerField()
    # Este campo clasifica si la acción es búsqueda, descanso, combate, etc.
    tipo = models.CharField(max_length=50, default="general")
    # Este campo registra la fecha de creación de la acción
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Este método devuelve el nombre de la acción para visualización"""
        return self.nombre


class EstadoJugador(models.Model):
    """
    Este modelo representa el estado actual del jugador durante el juego.
    Mantiene una relación uno a uno con el usuario y almacena todas sus estadísticas.
    """
    # Este campo establece una relación uno a uno con el modelo Usuario
    # delete=models.CASCADE asegura que al eliminar un usuario, se elimina su estado
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='estado_jugador')
    # Este campo almacena el nivel de vida del jugador (0-100)
    vida = models.IntegerField(default=100)
    # Este campo almacena el nivel de energía del jugador (0-100)
    energia = models.IntegerField(default=100)
    # Este campo almacena la cantidad de recursos disponibles para el jugador
    recursos = models.IntegerField(default=50)
    # Este campo cuenta cuántos días ha sobrevivido el jugador
    dias_sobrevividos = models.IntegerField(default=0)
    # Este campo registra si el jugador sigue vivo o ha muerto
    vivo = models.BooleanField(default=True)
    # Este campo registra la fecha de la última actualización del estado
    ultima_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        """Este método devuelve una representación del estado del jugador"""
        return f"Estado de {self.usuario.username} - Vida: {self.vida}, Energía: {self.energia}"
