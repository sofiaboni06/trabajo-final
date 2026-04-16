import requests
import json
from datetime import datetime

# Este script prueba todos los endpoints de la API del juego de supervivencia
# Verifica que cada endpoint funcione correctamente y retorna los resultados esperados

BASE_URL = "http://127.0.0.1:8000/api"

print("=" * 80)
print("PRUEBAS DE LA API - SURVIVE THE OUTBREAK")
print("=" * 80)
print()

# ============================================================
# PRUEBA 1: CREAR NUEVO USUARIO
# ============================================================
print("🔹 PRUEBA 1: Crear un nuevo usuario")
print("-" * 80)

user_data = {
    "username": f"jugador_test_{datetime.now().strftime('%H%M%S')}",
    "password": "prueba123"
}

respuesta = requests.post(f"{BASE_URL}/usuarios/", json=user_data)
print(f"Método: POST /usuarios/")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 201 else '❌ ERROR'}")
print(f"Respuesta:")
usuario = respuesta.json()
print(json.dumps(usuario, indent=2))

usuario_id = usuario['id']
print(f"\n✓ Usuario creado con ID: {usuario_id}")
print()

# ============================================================
# PRUEBA 2: LISTAR TODOS LOS USUARIOS
# ============================================================
print("🔹 PRUEBA 2: Listar todos los usuarios")
print("-" * 80)

respuesta = requests.get(f"{BASE_URL}/usuarios/")
print(f"Método: GET /usuarios/")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 200 else '❌ ERROR'}")
print(f"Cantidad de usuarios: {len(respuesta.json())}")
print()

# ============================================================
# PRUEBA 3: CONSULTAR ESTADO DE UN USUARIO
# ============================================================
print("🔹 PRUEBA 3: Consultar estado detallado del usuario (con relación)")
print("-" * 80)

respuesta = requests.get(f"{BASE_URL}/usuarios/{usuario_id}/estado/")
print(f"Método: GET /usuarios/{usuario_id}/estado/")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 200 else '❌ ERROR'}")
print(f"Respuesta:")
estado_inicial = respuesta.json()
print(json.dumps(estado_inicial, indent=2))

estado_jugador_id = estado_inicial['estado_jugador']['id']
print(f"\n✓ Estado del jugador obtenido. ID: {estado_jugador_id}")
print(f"  - Vida: {estado_inicial['estado_jugador']['vida']}")
print(f"  - Energía: {estado_inicial['estado_jugador']['energia']}")
print(f"  - Recursos: {estado_inicial['estado_jugador']['recursos']}")
print(f"  - Días sobrevividos: {estado_inicial['estado_jugador']['dias_sobrevividos']}")
print()

# ============================================================
# PRUEBA 4: LISTAR TODAS LAS ACCIONES
# ============================================================
print("🔹 PRUEBA 4: Listar todas las acciones disponibles")
print("-" * 80)

respuesta = requests.get(f"{BASE_URL}/acciones/")
print(f"Método: GET /acciones/")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 200 else '❌ ERROR'}")
acciones = respuesta.json()
print(f"Cantidad de acciones: {len(acciones)}")
print("\nAcciones disponibles:")
for accion in acciones:
    print(f"  - ID {accion['id']}: {accion['nombre']} ({accion['tipo']}) - Impacto: {accion['impacto_base']}")
print()

# ============================================================
# PRUEBA 5: EJECUTAR PRIMERA ACCIÓN
# ============================================================
print("🔹 PRUEBA 5: Ejecutar primera acción (Búsqueda)")
print("-" * 80)

accion_id = acciones[0]['id']
respuesta = requests.post(
    f"{BASE_URL}/estados/{estado_jugador_id}/ejecutar_accion/",
    json={"accion_id": accion_id}
)
print(f"Método: POST /estados/{estado_jugador_id}/ejecutar_accion/")
print(f"Acción ejecutada: {acciones[0]['nombre']}")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 200 else '❌ ERROR'}")
print(f"Respuesta:")
resultado1 = respuesta.json()
print(json.dumps(resultado1, indent=2))

print(f"\n✓ Acción ejecutada exitosamente")
print(f"  - Días sobrevividos ahora: {resultado1['nuevo_estado']['dias_sobrevividos']}")
print()

# ============================================================
# PRUEBA 6: EJECUTAR SEGUNDA ACCIÓN (DESCANSO)
# ============================================================
print("🔹 PRUEBA 6: Ejecutar segunda acción (Descanso)")
print("-" * 80)

accion_id = acciones[1]['id']
respuesta = requests.post(
    f"{BASE_URL}/estados/{estado_jugador_id}/ejecutar_accion/",
    json={"accion_id": accion_id}
)
print(f"Método: POST /estados/{estado_jugador_id}/ejecutar_accion/")
print(f"Acción ejecutada: {acciones[1]['nombre']}")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 200 else '❌ ERROR'}")
resultado2 = respuesta.json()
print(f"  - Días sobrevividos ahora: {resultado2['nuevo_estado']['dias_sobrevividos']}")
print()

# ============================================================
# PRUEBA 7: CONSULTAR ESTADO ACTUAL
# ============================================================
print("🔹 PRUEBA 7: Consultar estado actual del jugador")
print("-" * 80)

respuesta = requests.get(f"{BASE_URL}/estados/{estado_jugador_id}/")
print(f"Método: GET /estados/{estado_jugador_id}/")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 200 else '❌ ERROR'}")
estado_actual = respuesta.json()
print(f"Respuesta:")
print(json.dumps(estado_actual, indent=2))

print(f"\n✓ Estado actual del jugador:")
print(f"  - Vida: {estado_actual['vida']}")
print(f"  - Energía: {estado_actual['energia']}")
print(f"  - Recursos: {estado_actual['recursos']}")
print(f"  - Días sobrevividos: {estado_actual['dias_sobrevividos']}")
print(f"  - ¿Vivo?: {estado_actual['vivo']}")
print()

# ============================================================
# PRUEBA 8: VER RANKING
# ============================================================
print("🔹 PRUEBA 8: Consultar ranking de jugadores")
print("-" * 80)

respuesta = requests.get(f"{BASE_URL}/estados/ranking/")
print(f"Método: GET /estados/ranking/")
print(f"Status Code: {respuesta.status_code} {'✅ OK' if respuesta.status_code == 200 else '❌ ERROR'}")
ranking = respuesta.json()
print(f"Ranking:")
for i, jugador in enumerate(ranking, 1):
    print(f"  {i}. {jugador['usuario_nombre']} - Días: {jugador['dias_sobrevividos']}, Vida: {jugador['vida']}, Recursos: {jugador['recursos']}")
print()

# ============================================================
# PRUEBA 9: VALIDACIONES DE ERRORES
# ============================================================
print("🔹 PRUEBA 9: Validaciones de errores")
print("-" * 80)

# Error: Acción inválida
respuesta = requests.post(
    f"{BASE_URL}/estados/{estado_jugador_id}/ejecutar_accion/",
    json={"accion_id": 999}
)
print(f"Intento con acción inválida (ID 999):")
print(f"  Status Code: {respuesta.status_code} {'✅ OK (404 esperado)' if respuesta.status_code == 404 else ''}")

# Error: Sin acción_id
respuesta = requests.post(
    f"{BASE_URL}/estados/{estado_jugador_id}/ejecutar_accion/",
    json={}
)
print(f"Intento sin especificar acción_id:")
print(f"  Status Code: {respuesta.status_code} {'✅ OK (400 esperado)' if respuesta.status_code == 400 else ''}")
print(f"  Respuesta: {respuesta.json()}")
print()

# ============================================================
# RESUMEN FINAL
# ============================================================
print("=" * 80)
print("✅ TODAS LAS PRUEBAS COMPLETADAS")
print("=" * 80)
print()
print("RESULTADOS ESPERADOS:")
print("  ✓ Crear usuario: Status 201")
print("  ✓ Listar usuarios: Status 200")
print("  ✓ Consultar estado: Status 200 con relación EstadoJugador")
print("  ✓ Listar acciones: Status 200")
print("  ✓ Ejecutar acciones: Status 200 con cambios de estado")
print("  ✓ Ver ranking: Status 200 ordenado por días")
print("  ✓ Acción con jugador muerto: Status 400 (error validado)")
print()
print("Si todos los status son ✅ OK, la API funciona perfectamente.")
print("=" * 80)
