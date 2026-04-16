import requests
import json

# Este script demuestra cómo usar autenticación con JWT tokens
# Los tokens JWT permiten acceder a endpoints protegidos de forma segura

BASE_URL = "http://127.0.0.1:8000/api"

print("=" * 80)
print("PRUEBAS DE AUTENTICACIÓN CON JWT TOKENS")
print("=" * 80)
print()

# ============================================================
# PASO 1: CREAR UN USUARIO EN LA BD DE DJANGO (superusuario)
# ============================================================
print("🔹 PASO 1: Crear credenciales para login")
print("-" * 80)
print("IMPORTANTE: Primero crea un superusuario con:")
print("  python manage.py createsuperuser")
print()
print("Usa estas credenciales para las siguientes pruebas:")
print("  Username: admin")
print("  Password: (la que ingresaste)")
print()

# ============================================================
# PASO 2: OBTENER TOKEN JWT (LOGIN)
# ============================================================
print("🔹 PASO 2: Obtener JWT Token (LOGIN)")
print("-" * 80)

# Cambia 'admin' y 'admin123' por tus credenciales reales
login_data = {
    "username": "admin",
    "password": "admin123"
}

print(f"Enviando login con usuario: {login_data['username']}")
respuesta = requests.post(f"{BASE_URL}/login/", json=login_data)

print(f"Método: POST /login/")
print(f"Status Code: {respuesta.status_code}")

if respuesta.status_code == 200:
    tokens = respuesta.json()
    print("✅ Login exitoso!")
    print(f"\nRespuesta:")
    print(json.dumps(tokens, indent=2))
    
    access_token = tokens['access']
    refresh_token = tokens['refresh']
    
    print(f"\n✓ Token de acceso obtenido (primeros 50 caracteres):")
    print(f"  {access_token[:50]}...")
    print()
    
    # ============================================================
    # PASO 3: USAR EL TOKEN PARA ACCEDER A ENDPOINTS
    # ============================================================
    print("🔹 PASO 3: Usar el token para acceder a endpoints protegidos")
    print("-" * 80)
    
    # Se preparan los headers con el token
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    # Ejemplo: Listar usuarios
    print(f"Usando token en header: Authorization: Bearer {access_token[:30]}...")
    respuesta_usuarios = requests.get(f"{BASE_URL}/usuarios/", headers=headers)
    print(f"GET /usuarios/")
    print(f"Status Code: {respuesta_usuarios.status_code} {'✅ OK' if respuesta_usuarios.status_code == 200 else '❌ ERROR'}")
    print()
    
    # ============================================================
    # PASO 4: INTENTAR ACCESO SIN TOKEN (DEBE FALLAR)
    # ============================================================
    print("🔹 PASO 4: Intentar acceso sin token (debe rechazarse)")
    print("-" * 80)
    
    # Sin headers, sin token
    respuesta_sin_token = requests.get(f"{BASE_URL}/usuarios/")
    print(f"GET /usuarios/ (sin token)")
    print(f"Status Code: {respuesta_sin_token.status_code} {'❌ Rechazado (esperado)' if respuesta_sin_token.status_code != 200 else 'ERROR'}")
    print(f"Respuesta: {respuesta_sin_token.json()}")
    print()
    
    # ============================================================
    # PASO 5: REFRESCAR EL TOKEN
    # ============================================================
    print("🔹 PASO 5: Refrescar el token (obtener nuevo access token)")
    print("-" * 80)
    
    refresh_data = {
        "refresh": refresh_token
    }
    
    respuesta_refresh = requests.post(f"{BASE_URL}/token/refresh/", json=refresh_data)
    print(f"Método: POST /token/refresh/")
    print(f"Status Code: {respuesta_refresh.status_code} {'✅ OK' if respuesta_refresh.status_code == 200 else '❌ ERROR'}")
    
    if respuesta_refresh.status_code == 200:
        nuevo_token = respuesta_refresh.json()
        print(f"\n✓ Nuevo access token obtenido!")
        print(f"Nuevo token (primeros 50 caracteres):")
        print(f"  {nuevo_token['access'][:50]}...")
    print()
    
    # ============================================================
    # RESUMEN
    # ============================================================
    print("=" * 80)
    print("✅ AUTENTICACIÓN JWT FUNCIONANDO")
    print("=" * 80)
    print()
    print("RESUMEN:")
    print("  ✓ Login: Obtiene access_token y refresh_token")
    print("  ✓ Access Token: Se usa en el header 'Authorization: Bearer <TOKEN>'")
    print("  ✓ Refresh Token: Se usa para obtener un nuevo access_token")
    print("  ✓ Sin Token: Los endpoints rechazan la solicitud")
    print()
    print("FLUJO DE AUTENTICACIÓN:")
    print("  1. POST /login/ con credenciales")
    print("  2. Recibir access_token y refresh_token")
    print("  3. Usar access_token en header de solicitudes: Authorization: Bearer <TOKEN>")
    print("  4. Cuando expire, usar refresh_token en POST /token/refresh/")
    print("  5. Obtener nuevo access_token")
    print("=" * 80)

else:
    print(f"❌ Error en login: {respuesta.json()}")
    print()
    print("Asegúrate de:")
    print("  1. Ejecutar: python manage.py createsuperuser")
    print("  2. Usar las credenciales correctas")
    print("  3. El servidor Django está en ejecución")
