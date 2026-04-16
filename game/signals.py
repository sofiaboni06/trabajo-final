from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Usuario, EstadoJugador

# En este módulo se definen las señales (signals) de Django que se ejecutan automáticamente
# cuando ocurren eventos específicos en los modelos. En este caso, se crea el estado del jugador
# automáticamente cuando se crea un nuevo usuario.


@receiver(post_save, sender=Usuario)
def crear_estado_jugador(sender, instance, created, **kwargs):
    """
    Esta función se ejecuta automáticamente después de que se guarda un Usuario.
    Si el usuario es nuevo (created=True), crea automáticamente su estado inicial.
    
    Parámetros:
    - sender: El modelo que envía la señal (Usuario)
    - instance: La instancia del Usuario que fue guardada
    - created: Boolean que indica si el usuario es nuevo
    - **kwargs: Argumentos adicionales de la señal
    """
    # Se verifica si el usuario es nuevo
    if created:
        # Se crea un nuevo estado para el usuario con los valores por defecto
        EstadoJugador.objects.create(usuario=instance)


@receiver(post_save, sender=Usuario)
def guardar_estado_jugador(sender, instance, **kwargs):
    """
    Esta función se ejecuta automáticamente después de que se guarda un Usuario.
    Se asegura de que si el usuario tiene un estado, ese estado también se guarde.
    
    Parámetros:
    - sender: El modelo que envía la señal (Usuario)
    - instance: La instancia del Usuario que fue guardada
    - **kwargs: Argumentos adicionales de la señal
    """
    # Se verifica si el usuario tiene un estado asociado
    if hasattr(instance, 'estado_jugador'):
        # Se guarda el estado del jugador
        instance.estado_jugador.save()
