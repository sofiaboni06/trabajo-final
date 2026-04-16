from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
import random
from .models import Usuario, Accion, EstadoJugador
from .serializers import UsuarioSerializer, AccionSerializer, EstadoJugadorSerializer, UsuarioDetailSerializer

# En este módulo se definen las vistas de la API REST que manejan las peticiones HTTP.
# Las vistas implementan la lógica del juego y gestionan las interacciones entre usuarios y acciones.


class UsuarioViewSet(viewsets.ModelViewSet):
    """
    Este conjunto de vistas gestiona todas las operaciones relacionadas con los usuarios.
    Proporciona endpoints para crear usuarios y consultar sus estados.
    """
    # Este atributo especifica qué modelo se utiliza en esta vista
    queryset = Usuario.objects.all()
    # Este atributo especifica qué serializador se utiliza para convertir datos
    serializer_class = UsuarioSerializer

    def create(self, request, *args, **kwargs):
        """
        Este método se ejecuta cuando se realiza una solicitud POST para crear un nuevo usuario.
        Valida los datos, crea el usuario y su estado inicial, luego retorna la respuesta.
        """
        # Se obtiene el serializador con los datos del cliente
        serializer = self.get_serializer(data=request.data)
        # Se validan los datos del cliente
        serializer.is_valid(raise_exception=True)
        # Se ejecuta el método create que crea el usuario y su estado
        self.perform_create(serializer)
        # Se retorna una respuesta exitosa con los datos del usuario creado
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['get'])
    def estado(self, request, pk=None):
        """
        Este método personalizado proporciona un endpoint para consultar el estado detallado de un usuario.
        Retorna toda la información del usuario incluyendo sus estadísticas de juego.
        """
        # Se obtiene el usuario solicitado del identificador proporcionado
        usuario = self.get_object()
        # Se utiliza el serializador de detalle que incluye el estado del jugador
        serializer = UsuarioDetailSerializer(usuario)
        # Se retorna la respuesta con los datos del usuario y su estado
        return Response(serializer.data)


class AccionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Este conjunto de vistas gestiona las acciones disponibles en el juego.
    Solo permite leer las acciones, no modificarlas.
    """
    # Este atributo especifica qué modelo se utiliza en esta vista
    queryset = Accion.objects.all()
    # Este atributo especifica qué serializador se utiliza para convertir datos
    serializer_class = AccionSerializer


class EstadoJugadorViewSet(viewsets.ModelViewSet):
    """
    Este conjunto de vistas gestiona el estado actual de los jugadores.
    Proporciona endpoints para consultar el estado, ejecutar acciones y ver rankings.
    """
    # Este atributo especifica qué modelo se utiliza en esta vista
    queryset = EstadoJugador.objects.all()
    # Este atributo especifica qué serializador se utiliza para convertir datos
    serializer_class = EstadoJugadorSerializer

    @action(detail=False, methods=['get'])
    def mi_estado(self, request):
        """
        Este método personalizado proporciona un endpoint para que los usuarios consulten su propio estado.
        Utiliza la información del usuario autenticado para recuperar su estado específico.
        """
        # Se verifica que el usuario esté autenticado
        if not request.user.is_authenticated:
            # Si no está autenticado, se retorna un error de autorización
            return Response({'error': 'Usuario no autenticado'}, status=status.HTTP_401_UNAUTHORIZED)
        
        # Se obtiene el estado del jugador basado en el usuario autenticado
        try:
            # Se busca el estado del usuario mediante su identificador
            estado = EstadoJugador.objects.get(usuario__id=request.user.id)
            # Se serializa el estado para enviarlo al cliente
            serializer = self.get_serializer(estado)
            # Se retorna la respuesta con el estado del jugador
            return Response(serializer.data)
        except EstadoJugador.DoesNotExist:
            # Si el estado no existe, se retorna un error no encontrado
            return Response({'error': 'Estado del jugador no encontrado'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'])
    def ranking(self, request):
        """
        Este método personalizado proporciona un endpoint que retorna un ranking de jugadores.
        Ordena los jugadores por la cantidad de días sobrevividos en orden descendente.
        """
        # Se obtienen todos los estados de jugadores ordenados por días sobrevividos (descendente)
        ranking = EstadoJugador.objects.all().order_by('-dias_sobrevividos')
        # Se serializa la información del ranking
        serializer = self.get_serializer(ranking, many=True)
        # Se retorna la respuesta con el ranking de jugadores
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def ejecutar_accion(self, request, pk=None):
        """
        Este método personalizado ejecuta una acción del juego sobre el estado de un jugador.
        Modifica los atributos del jugador según la acción realizada y el azar.
        """
        # Se obtiene el estado del jugador del identificador proporcionado
        estado_jugador = self.get_object()
        
        # Se verifica que el jugador esté vivo antes de ejecutar la acción
        if not estado_jugador.vivo:
            # Si el jugador está muerto, retorna un error indicando que no puede jugar
            return Response({'error': 'El jugador está muerto'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Se obtiene el identificador de la acción del cuerpo de la solicitud
        accion_id = request.data.get('accion_id')
        
        # Se verifica que se haya proporcionado un identificador de acción
        if not accion_id:
            # Si no se proporciona, retorna un error indicando el dato faltante
            return Response({'error': 'accion_id es requerido'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Se obtiene la acción correspondiente del identificador proporcionado
        accion = get_object_or_404(Accion, id=accion_id)
        
        # Se calcula un factor aleatorio para añadir variabilidad a los resultados (entre 0.5 y 1.5)
        factor_aleatorio = random.uniform(0.5, 1.5)
        
        # Se calcula el impacto total de la acción multiplicando el impacto base por el factor aleatorio
        impacto_total = int(accion.impacto_base * factor_aleatorio)
        
        # Se inicializa un diccionario para almacenar los cambios realizados
        cambios = {
            'accion': accion.nombre,
            'impacto': impacto_total,
            'detalles': {}
        }
        
        # Se aplican diferentes efectos según el tipo de acción
        if accion.tipo == 'busqueda':
            # Si es una búsqueda, se aumentan los recursos
            estado_jugador.recursos += impacto_total
            cambios['detalles']['recursos_ganados'] = impacto_total
            
        elif accion.tipo == 'descanso':
            # Si es descanso, se aumenta la energía
            estado_jugador.energia = min(100, estado_jugador.energia + impacto_total)
            cambios['detalles']['energia_ganada'] = impacto_total
            
        elif accion.tipo == 'combate':
            # Si es combate, se reduce la vida
            estado_jugador.vida -= abs(impacto_total)
            cambios['detalles']['vida_perdida'] = abs(impacto_total)
            
        else:
            # Por defecto, cualquier acción reduce la energía ligeramente
            estado_jugador.energia -= 10
            cambios['detalles']['energia_perdida'] = 10
        
        # Se asegura que los valores nunca sean negativos
        estado_jugador.vida = max(0, estado_jugador.vida)
        estado_jugador.energia = max(0, estado_jugador.energia)
        estado_jugador.recursos = max(0, estado_jugador.recursos)
        
        # Se aumenta el contador de días sobrevividos
        estado_jugador.dias_sobrevividos += 1
        
        # Se verifica si el jugador ha muerto
        if estado_jugador.vida <= 0 or estado_jugador.energia <= 0:
            # Si la vida o energía llega a cero, el jugador muere
            estado_jugador.vivo = False
            cambios['muerto'] = True
        
        # Se guardan los cambios en la base de datos
        estado_jugador.save()
        
        # Se serializa el nuevo estado del jugador
        serializer = self.get_serializer(estado_jugador)
        
        # Se prepara la respuesta con el resultado de la acción y el nuevo estado
        respuesta = {
            'resultado_accion': cambios,
            'nuevo_estado': serializer.data
        }
        
        # Se retorna la respuesta con los cambios y el nuevo estado
        return Response(respuesta, status=status.HTTP_200_OK)
