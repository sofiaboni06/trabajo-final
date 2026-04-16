"""
Este archivo contiene ejemplos de uso de la API del juego de supervivencia.
Se pueden utilizar estos ejemplos con herramientas como Postman o curl para probar la API.
"""

# EJEMPLOS DE SOLICITUDES A LA API

# ============================================================
# 1. CREAR UN NUEVO USUARIO
# ============================================================
# Este endpoint se encarga de crear un nuevo jugador en el sistema.
# Se debe enviar el nombre de usuario y contraseña en formato JSON.

"""
POST http://127.0.0.1:8000/api/usuarios/
Content-Type: application/json

{
    "username": "jugador1",
    "password": "contraseña123"
}

RESPUESTA ESPERADA (201 Created):
{
    "id": 1,
    "username": "jugador1",
    "password": "contraseña123"
}
"""

# ============================================================
# 2. LISTAR TODOS LOS USUARIOS
# ============================================================
# Este endpoint devuelve la lista de todos los usuarios registrados.

"""
GET http://127.0.0.1:8000/api/usuarios/

RESPUESTA ESPERADA (200 OK):
[
    {
        "id": 1,
        "username": "jugador1",
        "password": "contraseña123"
    }
]
"""

# ============================================================
# 3. CONSULTAR ESTADO DETALLADO DE UN USUARIO
# ============================================================
# Este endpoint devuelve la información completa del usuario incluyendo su estado actual en el juego.

"""
GET http://127.0.0.1:8000/api/usuarios/1/estado/

RESPUESTA ESPERADA (200 OK):
{
    "id": 1,
    "username": "jugador1",
    "estado_jugador": {
        "id": 1,
        "usuario": 1,
        "usuario_nombre": "jugador1",
        "vida": 100,
        "energia": 100,
        "recursos": 50,
        "dias_sobrevividos": 0,
        "vivo": true
    }
}
"""

# ============================================================
# 4. LISTAR TODAS LAS ACCIONES DISPONIBLES
# ============================================================
# Este endpoint devuelve todas las acciones que los jugadores pueden ejecutar durante el juego.

"""
GET http://127.0.0.1:8000/api/acciones/

RESPUESTA ESPERADA (200 OK):
[
    {
        "id": 1,
        "nombre": "Buscar comida",
        "descripcion": "El jugador busca alimentos en el área circundante",
        "impacto_base": 30,
        "tipo": "busqueda"
    },
    {
        "id": 2,
        "nombre": "Descansar",
        "descripcion": "El jugador toma un descanso para recuperar energía",
        "impacto_base": 40,
        "tipo": "descanso"
    },
    {
        "id": 3,
        "nombre": "Combatir infectados",
        "descripcion": "El jugador se enfrenta a infectados en la zona",
        "impacto_base": -25,
        "tipo": "combate"
    }
]
"""

# ============================================================
# 5. CONSULTAR EL ESTADO DEL JUGADOR AUTENTICADO
# ============================================================
# Este endpoint devuelve el estado actual del jugador que hace la solicitud.
# Requiere autenticación del usuario.

"""
GET http://127.0.0.1:8000/api/estados/mi_estado/

RESPUESTA ESPERADA (200 OK):
{
    "id": 1,
    "usuario": 1,
    "usuario_nombre": "jugador1",
    "vida": 100,
    "energia": 100,
    "recursos": 50,
    "dias_sobrevividos": 0,
    "vivo": true
}
"""

# ============================================================
# 6. EJECUTAR UNA ACCIÓN
# ============================================================
# Este endpoint ejecuta una acción sobre el estado del jugador.
# Modifica vida, energía, recursos y días sobrevividos según la acción.
# El resultado incluye un componente aleatorio para mayor variabilidad.

"""
POST http://127.0.0.1:8000/api/estados/1/ejecutar_accion/
Content-Type: application/json

{
    "accion_id": 1
}

RESPUESTA ESPERADA (200 OK):
{
    "resultado_accion": {
        "accion": "Buscar comida",
        "impacto": 42,
        "detalles": {
            "recursos_ganados": 42
        }
    },
    "nuevo_estado": {
        "id": 1,
        "usuario": 1,
        "usuario_nombre": "jugador1",
        "vida": 100,
        "energia": 100,
        "recursos": 92,
        "dias_sobrevividos": 1,
        "vivo": true
    }
}
"""

# ============================================================
# 7. OBTENER EL RANKING DE JUGADORES
# ============================================================
# Este endpoint devuelve una lista de todos los jugadores ordenados por días sobrevividos.
# Los jugadores que más días han sobrevivido aparecen primero.

"""
GET http://127.0.0.1:8000/api/estados/ranking/

RESPUESTA ESPERADA (200 OK):
[
    {
        "id": 1,
        "usuario": 1,
        "usuario_nombre": "jugador1",
        "vida": 100,
        "energia": 85,
        "recursos": 92,
        "dias_sobrevividos": 5,
        "vivo": true
    },
    {
        "id": 2,
        "usuario": 2,
        "usuario_nombre": "jugador2",
        "vida": 80,
        "energia": 70,
        "recursos": 100,
        "dias_sobrevividos": 3,
        "vivo": true
    }
]
"""

# ============================================================
# EJEMPLO DE FLUJO COMPLETO DE JUEGO
# ============================================================

"""
1. Crear un usuario
   POST /api/usuarios/ -> Recibir id=1

2. Listar acciones disponibles
   GET /api/acciones/ -> Recibir lista de acciones

3. Ejecutar primera acción (Buscar comida)
   POST /api/estados/1/ejecutar_accion/ con {"accion_id": 1}

4. Ejecutar segunda acción (Descansar)
   POST /api/estados/1/ejecutar_accion/ con {"accion_id": 2}

5. Ejecutar tercera acción (Combatir infectados)
   POST /api/estados/1/ejecutar_accion/ con {"accion_id": 3}

6. Consultar estado actual
   GET /api/usuarios/1/estado/

7. Ver el ranking completo
   GET /api/estados/ranking/
"""

# ============================================================
# CÓDIGOS DE ESTADO HTTP ESPERADOS
# ============================================================

"""
200 OK: La solicitud fue exitosa
201 Created: Un nuevo recurso fue creado exitosamente
400 Bad Request: La solicitud contiene datos inválidos o incompletos
401 Unauthorized: El usuario no está autenticado
404 Not Found: El recurso solicitado no existe
500 Internal Server Error: Error en el servidor
"""
