from rest_framework import serializers
from .models import Usuario, Accion, EstadoJugador

# En este módulo se definen los serializadores que convierten los modelos de Django
# a formato JSON para las respuestas de la API. Los serializadores también validan
# los datos de entrada desde los clientes.

class UsuarioSerializer(serializers.ModelSerializer):
    """
    Este serializador se encarga de convertir el modelo Usuario a formato JSON.
    Se utiliza para crear nuevos usuarios y mostrar sus datos en las respuestas de la API.
    """
    class Meta:
        # Este parámetro especifica el modelo a serializar
        model = Usuario
        # Estos campos se incluirán en la serialización
        fields = ['id', 'username', 'password']

    def create(self, validated_data):
        """
        Este método se ejecuta cuando se crea un nuevo usuario desde la API.
        Almacena el usuario en la base de datos.
        La señal de Django crea automáticamente el estado del jugador.
        """
        # Se crea la instancia del usuario con los datos validados
        usuario = Usuario.objects.create(**validated_data)
        # La señal post_save se ejecuta automáticamente y crea el EstadoJugador
        return usuario


class AccionSerializer(serializers.ModelSerializer):
    """
    Este serializador convierte el modelo Accion a formato JSON.
    Se utiliza para mostrar las acciones disponibles en la API.
    """
    class Meta:
        # Este parámetro especifica el modelo a serializar
        model = Accion
        # Estos campos se incluirán en la serialización
        fields = ['id', 'nombre', 'descripcion', 'impacto_base', 'tipo']


class EstadoJugadorSerializer(serializers.ModelSerializer):
    """
    Este serializador convierte el modelo EstadoJugador a formato JSON.
    Se utiliza para mostrar el estado actual del jugador en las respuestas.
    """
    # Este campo añade el nombre de usuario en la respuesta para mayor claridad
    usuario_nombre = serializers.CharField(source='usuario.username', read_only=True)

    class Meta:
        # Este parámetro especifica el modelo a serializar
        model = EstadoJugador
        # Estos campos se incluirán en la serialización
        fields = ['id', 'usuario', 'usuario_nombre', 'vida', 'energia', 'recursos', 'dias_sobrevividos', 'vivo']


class UsuarioDetailSerializer(serializers.ModelSerializer):
    """
    Este serializador es una versión extendida del serializador Usuario.
    Incluye el estado del jugador para dar una visión completa del usuario y sus estadísticas.
    """
    # Este campo anida el estado del jugador en la respuesta
    estado_jugador = EstadoJugadorSerializer(read_only=True)

    class Meta:
        # Este parámetro especifica el modelo a serializar
        model = Usuario
        # Estos campos se incluirán en la serialización
        fields = ['id', 'username', 'estado_jugador']
