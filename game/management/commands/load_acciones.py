from django.core.management.base import BaseCommand
from game.models import Accion

# En este módulo se define un comando personalizado de Django para cargar datos de prueba.
# El comando crea acciones predefinidas que se pueden utilizar en el juego.


class Command(BaseCommand):
    """
    Este comando se encarga de cargar datos iniciales de acciones en la base de datos.
    Se utiliza para inicializar el juego con un conjunto de acciones disponibles.
    """
    # Este atributo proporciona una descripción corta del comando
    help = 'Carga las acciones iniciales para el juego'

    def handle(self, *args, **options):
        """
        Este método se ejecuta cuando se invoca el comando.
        Crea un conjunto de acciones predefinidas para que los jugadores las puedan utilizar.
        """
        # Se verifica si ya existen acciones en la base de datos
        if Accion.objects.exists():
            # Si ya existen, se muestra un mensaje informativo
            self.stdout.write(self.style.WARNING('Las acciones ya existen en la base de datos'))
            return

        # Se crea una lista con todas las acciones que se cargaran inicialmente
        acciones = [
            {
                'nombre': 'Buscar comida',
                'descripcion': 'El jugador busca alimentos en el área circundante',
                'impacto_base': 30,
                'tipo': 'busqueda'
            },
            {
                'nombre': 'Descansar',
                'descripcion': 'El jugador toma un descanso para recuperar energía',
                'impacto_base': 40,
                'tipo': 'descanso'
            },
            {
                'nombre': 'Combatir infectados',
                'descripcion': 'El jugador se enfrenta a infectados en la zona',
                'impacto_base': -25,
                'tipo': 'combate'
            },
            {
                'nombre': 'Explorar refugio',
                'descripcion': 'El jugador explora un refugio abandonado en busca de suministros',
                'impacto_base': 50,
                'tipo': 'busqueda'
            },
            {
                'nombre': 'Construir barricada',
                'descripcion': 'El jugador construye una barricada para protegerse',
                'impacto_base': -15,
                'tipo': 'general'
            },
            {
                'nombre': 'Dormir profundamente',
                'descripcion': 'El jugador duerme durante varias horas para recuperarse completamente',
                'impacto_base': 60,
                'tipo': 'descanso'
            },
        ]

        # Se itera sobre cada acción y se crea en la base de datos
        for accion_data in acciones:
            # Se crea la instancia de la acción con los datos proporcionados
            accion = Accion.objects.create(**accion_data)
            # Se muestra un mensaje informativo de que la acción fue creada
            self.stdout.write(self.style.SUCCESS(f'Acción creada: {accion.nombre}'))

        # Se muestra un mensaje de éxito al finalizar la carga de datos
        self.stdout.write(self.style.SUCCESS('Todas las acciones han sido cargadas exitosamente'))
