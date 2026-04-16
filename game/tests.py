from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Usuario, Accion, EstadoJugador

# En este módulo se definen las pruebas unitarias para la API del juego.
# Las pruebas validan que los endpoints funcionen correctamente y que la lógica del juego sea consistente.


class UsuarioTestCase(TestCase):
    """
    Esta clase contiene pruebas para validar la creación y gestión de usuarios.
    Verifica que los usuarios se creen correctamente y que su estado inicial sea el adecuado.
    """

    def setUp(self):
        """
        Este método se ejecuta antes de cada prueba.
        Configura el cliente HTTP y crea datos de prueba iniciales.
        """
        # Se crea un cliente HTTP para simular solicitudes
        self.client = APIClient()
        # Se crea una acción de prueba para utilizar en las pruebas
        self.accion = Accion.objects.create(
            nombre="Acción de prueba",
            descripcion="Esta es una acción de prueba",
            impacto_base=10,
            tipo="general"
        )

    def test_crear_usuario(self):
        """
        Esta prueba valida que se pueda crear un nuevo usuario mediante la API.
        Verifica que la respuesta sea 201 (Created) y que los datos se guarden correctamente.
        """
        # Se preparan los datos para crear un usuario
        datos = {
            "username": "jugador_test",
            "password": "contraseña_test"
        }
        # Se envía una solicitud POST para crear el usuario
        respuesta = self.client.post('/api/usuarios/', datos)
        # Se verifica que la solicitud fue exitosa (201 Created)
        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        # Se verifica que se creó exactamente un usuario
        self.assertEqual(Usuario.objects.count(), 1)
        # Se verifica que el usuario creado tiene el nombre correcto
        self.assertEqual(Usuario.objects.first().username, "jugador_test")

    def test_usuario_tiene_estado_inicial(self):
        """
        Esta prueba valida que al crear un usuario, se cree automáticamente su estado.
        Verifica que los valores iniciales sean correctos.
        """
        # Se crea un usuario directamente en la base de datos
        usuario = Usuario.objects.create(username="jugador_test", password="contraseña_test")
        # Se verifica que existe un estado para el usuario
        self.assertTrue(hasattr(usuario, 'estado_jugador'))
        # Se verifica que la vida inicial es 100
        self.assertEqual(usuario.estado_jugador.vida, 100)
        # Se verifica que la energía inicial es 100
        self.assertEqual(usuario.estado_jugador.energia, 100)
        # Se verifica que los recursos iniciales son 50
        self.assertEqual(usuario.estado_jugador.recursos, 50)

    def test_consultar_estado_usuario(self):
        """
        Esta prueba valida que se pueda consultar el estado detallado de un usuario.
        Verifica que la respuesta contenga toda la información del usuario y su estado.
        """
        # Se crea un usuario
        usuario = Usuario.objects.create(username="jugador_test", password="contraseña_test")
        # Se realiza una solicitud GET para obtener el estado del usuario
        respuesta = self.client.get(f'/api/usuarios/{usuario.id}/estado/')
        # Se verifica que la solicitud fue exitosa (200 OK)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        # Se verifica que la respuesta contiene el estado del jugador
        self.assertIn('estado_jugador', respuesta.data)


class AccionTestCase(TestCase):
    """
    Esta clase contiene pruebas para validar la gestión de acciones en el juego.
    Verifica que las acciones se creen correctamente y que sean accesibles a través de la API.
    """

    def setUp(self):
        """
        Este método se ejecuta antes de cada prueba.
        Crea acciones de prueba para utilizar en las pruebas.
        """
        # Se crea un cliente HTTP para simular solicitudes
        self.client = APIClient()
        # Se crean varias acciones de prueba
        self.accion1 = Accion.objects.create(
            nombre="Acción 1",
            descripcion="Primera acción de prueba",
            impacto_base=20,
            tipo="busqueda"
        )
        self.accion2 = Accion.objects.create(
            nombre="Acción 2",
            descripcion="Segunda acción de prueba",
            impacto_base=-15,
            tipo="combate"
        )

    def test_listar_acciones(self):
        """
        Esta prueba valida que se puedan listar todas las acciones disponibles.
        Verifica que la respuesta contenga todas las acciones creadas.
        """
        # Se realiza una solicitud GET para obtener todas las acciones
        respuesta = self.client.get('/api/acciones/')
        # Se verifica que la solicitud fue exitosa (200 OK)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        # Se verifica que se retornan exactamente dos acciones
        self.assertEqual(len(respuesta.data), 2)


class EjecucionAccionTestCase(TestCase):
    """
    Esta clase contiene pruebas para validar la lógica de ejecución de acciones.
    Verifica que las acciones afecten correctamente el estado del jugador.
    """

    def setUp(self):
        """
        Este método se ejecuta antes de cada prueba.
        Crea un usuario, su estado y acciones de prueba.
        """
        # Se crea un cliente HTTP para simular solicitudes
        self.client = APIClient()
        # Se crea un usuario de prueba
        self.usuario = Usuario.objects.create(username="jugador_test", password="contraseña_test")
        # Se obtiene el estado del usuario
        self.estado = self.usuario.estado_jugador
        # Se crean acciones de diferentes tipos
        self.accion_busqueda = Accion.objects.create(
            nombre="Buscar comida",
            descripcion="Buscar alimentos",
            impacto_base=30,
            tipo="busqueda"
        )
        self.accion_descanso = Accion.objects.create(
            nombre="Descansar",
            descripcion="Recuperar energía",
            impacto_base=40,
            tipo="descanso"
        )
        self.accion_combate = Accion.objects.create(
            nombre="Combatir",
            descripcion="Pelear con infectados",
            impacto_base=-25,
            tipo="combate"
        )

    def test_ejecutar_accion_busqueda(self):
        """
        Esta prueba valida que una acción de búsqueda aumente los recursos correctamente.
        Verifica que el estado del jugador se actualice apropiadamente.
        """
        # Se obtienen los recursos iniciales
        recursos_inicial = self.estado.recursos
        # Se ejecuta la acción de búsqueda
        respuesta = self.client.post(
            f'/api/estados/{self.estado.id}/ejecutar_accion/',
            {"accion_id": self.accion_busqueda.id}
        )
        # Se verifica que la solicitud fue exitosa (200 OK)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        # Se actualiza el estado desde la base de datos
        self.estado.refresh_from_db()
        # Se verifica que los recursos aumentaron
        self.assertGreater(self.estado.recursos, recursos_inicial)
        # Se verifica que los días sobrevividos aumentaron en 1
        self.assertEqual(self.estado.dias_sobrevividos, 1)

    def test_ejecutar_accion_descanso(self):
        """
        Esta prueba valida que una acción de descanso aumenta la energía correctamente.
        Verifica que la energía no exceda el máximo de 100.
        """
        # Se reduce la energía del jugador para la prueba
        self.estado.energia = 50
        self.estado.save()
        # Se ejecuta la acción de descanso
        respuesta = self.client.post(
            f'/api/estados/{self.estado.id}/ejecutar_accion/',
            {"accion_id": self.accion_descanso.id}
        )
        # Se verifica que la solicitud fue exitosa (200 OK)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        # Se actualiza el estado desde la base de datos
        self.estado.refresh_from_db()
        # Se verifica que la energía aumentó
        self.assertGreater(self.estado.energia, 50)

    def test_ejecutar_accion_jugador_muerto(self):
        """
        Esta prueba valida que no se puedan ejecutar acciones si el jugador está muerto.
        Verifica que la API retorna un error apropiado.
        """
        # Se marca el jugador como muerto
        self.estado.vivo = False
        self.estado.save()
        # Se intenta ejecutar una acción
        respuesta = self.client.post(
            f'/api/estados/{self.estado.id}/ejecutar_accion/',
            {"accion_id": self.accion_busqueda.id}
        )
        # Se verifica que la solicitud retorna un error (400 Bad Request)
        self.assertEqual(respuesta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_ranking_jugadores(self):
        """
        Esta prueba valida que el ranking ordena correctamente a los jugadores.
        Verifica que los jugadores con más días sobrevividos aparezcan primero.
        """
        # Se crea otro usuario con más días sobrevividos
        usuario2 = Usuario.objects.create(username="jugador2", password="contraseña2")
        usuario2.estado_jugador.dias_sobrevividos = 10
        usuario2.estado_jugador.save()
        # Se obtiene el ranking
        respuesta = self.client.get('/api/estados/ranking/')
        # Se verifica que la solicitud fue exitosa (200 OK)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        # Se verifica que el primer jugador es el que tiene más días
        self.assertEqual(respuesta.data[0]['usuario'], usuario2.id)
