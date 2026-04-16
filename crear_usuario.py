import requests

# Este script crea un usuario en la API del juego de supervivencia
# Se conecta al servidor Django y envía los datos del nuevo jugador

# URL del endpoint para crear usuarios
url = "http://127.0.0.1:8000/api/usuarios/"

# Datos del nuevo usuario a crear
# El username debe ser único en el sistema
# La contraseña se almacena tal como se proporciona
datos = {
    "username": "jugador1",
    "password": "seguro123"
}

# Se envía la solicitud POST al servidor
print("Creando usuario...")
respuesta = requests.post(url, json=datos)

# Se verifica si la solicitud fue exitosa
if respuesta.status_code == 201:
    # La respuesta contiene los datos del usuario creado
    usuario = respuesta.json()
    print("✅ Usuario creado exitosamente!")
    print(f"ID: {usuario['id']}")
    print(f"Username: {usuario['username']}")
else:
    # Si hay error, se muestra el mensaje de error
    print(f"❌ Error: {respuesta.status_code}")
    print(respuesta.json())
