# Hackathon: Survive the Outbreak API

## Descripción del Proyecto

Este proyecto implementa una API REST con Django y Django REST Framework que simula un juego de supervivencia. En él, los usuarios toman decisiones estratégicas y gestionan recursos para mantenerse con vida el mayor tiempo posible. El sistema incluye relaciones entre tablas, lógica de juego con componentes aleatorios y endpoints completamente funcionales.

## Características Principales

- **Modelo de datos estructurado**: Tres tablas (Usuario, Acción, EstadoJugador) con relaciones adecuadas
- **API REST completa**: Endpoints para crear usuarios, ejecutar acciones, consultar estado y ver ranking
- **Lógica de juego**: Sistema de recursos, vida, energía y días sobrevividos
- **Componente aleatorio**: Las acciones tienen resultados variables basados en la aleatoriedad
- **Panel de administración**: Gestión de usuarios, acciones y estados desde Django Admin

## Instalación y Configuración

### 1. Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### 2. Crear el Entorno Virtual

```bash
# Navegar a la carpeta del proyecto
cd Proyecto-Final

# Crear el entorno virtual
python -m venv venv

# Activar el entorno virtual
# En Windows:
.\venv\Scripts\activate

# En macOS/Linux:
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install django djangorestframework
```

### 4. Ejecutar Migraciones

```bash
python manage.py migrate
```

### 5. Cargar Datos Iniciales

Se incluye un comando para cargar acciones de prueba:

```bash
python manage.py load_acciones
```

### 6. Crear Superusuario (Opcional)

Para acceder al panel de administración:

```bash
python manage.py createsuperuser
```

### 7. Iniciar el Servidor

```bash
python manage.py runserver
```

El servidor estará disponible en: `http://127.0.0.1:8000/`

## Endpoints Implementados

### Base URL
`http://127.0.0.1:8000/api/`

### Usuarios

#### Crear un nuevo usuario
**POST** `/api/usuarios/`

```json
{
    "username": "jugador1",
    "password": "contraseña123"
}
```

**Respuesta:**
```json
{
    "id": 1,
    "username": "jugador1",
    "password": "contraseña123"
}
```

#### Consultar estado de un usuario
**GET** `/api/usuarios/{id}/estado/`

**Respuesta:**
```json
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
```

### Acciones

#### Listar todas las acciones disponibles
**GET** `/api/acciones/`

**Respuesta:**
```json
[
    {
        "id": 1,
        "nombre": "Buscar comida",
        "descripcion": "El jugador busca alimentos en el área circundante",
        "impacto_base": 30,
        "tipo": "busqueda"
    },
    ...
]
```

### Estado del Jugador

#### Consultar el estado del jugador autenticado
**GET** `/api/estados/mi_estado/`

**Respuesta:**
```json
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
```

#### Ejecutar una acción
**POST** `/api/estados/{id}/ejecutar_accion/`

```json
{
    "accion_id": 1
}
```

**Respuesta:**
```json
{
    "resultado_accion": {
        "accion": "Buscar comida",
        "impacto": 45,
        "detalles": {
            "recursos_ganados": 45
        }
    },
    "nuevo_estado": {
        "id": 1,
        "usuario": 1,
        "usuario_nombre": "jugador1",
        "vida": 100,
        "energia": 100,
        "recursos": 95,
        "dias_sobrevividos": 1,
        "vivo": true
    }
}
```

#### Obtener ranking de jugadores
**GET** `/api/estados/ranking/`

**Respuesta:**
```json
[
    {
        "id": 2,
        "usuario": 2,
        "usuario_nombre": "jugador2",
        "vida": 85,
        "energia": 60,
        "recursos": 120,
        "dias_sobrevividos": 15,
        "vivo": true
    },
    {
        "id": 1,
        "usuario": 1,
        "usuario_nombre": "jugador1",
        "vida": 100,
        "energia": 100,
        "recursos": 95,
        "dias_sobrevividos": 5,
        "vivo": true
    }
]
```

## Estructura del Proyecto

```
Proyecto-Final/
├── venv/                          # Entorno virtual
├── manage.py                      # Script de gestión de Django
├── survival_api/                  # Configuración del proyecto
│   ├── __init__.py
│   ├── settings.py                # Configuración del proyecto
│   ├── urls.py                    # Rutas principales
│   ├── asgi.py
│   └── wsgi.py
├── game/                          # Aplicación del juego
│   ├── migrations/                # Migraciones de base de datos
│   ├── management/                # Comandos personalizados
│   │   └── commands/
│   │       └── load_acciones.py   # Comando para cargar acciones
│   ├── models.py                  # Modelos de base de datos
│   ├── views.py                   # Vistas (endpoints)
│   ├── serializers.py             # Serializadores
│   ├── urls.py                    # Rutas de la aplicación
│   ├── admin.py                   # Configuración de administración
│   └── apps.py
├── db.sqlite3                     # Base de datos SQLite
└── README.md                      # Este archivo
```

## Modelos de Datos

### Usuario

Representa un jugador en el sistema.

```python
- username: CharField (máx 100 caracteres, único)
- password: CharField (máx 255 caracteres)
- fecha_creacion: DateTimeField (automático)
```

### Accion

Representa una acción que un jugador puede ejecutar.

```python
- nombre: CharField (máx 100 caracteres)
- descripcion: TextField
- impacto_base: IntegerField
- tipo: CharField (máx 50 caracteres: 'busqueda', 'descanso', 'combate', 'general')
- fecha_creacion: DateTimeField (automático)
```

### EstadoJugador

Representa el estado actual de un jugador durante el juego.

```python
- usuario: OneToOneField (relación uno a uno con Usuario)
- vida: IntegerField (rango 0-100)
- energia: IntegerField (rango 0-100)
- recursos: IntegerField (mayor o igual a 0)
- dias_sobrevividos: IntegerField (contador de días)
- vivo: BooleanField (indica si el jugador sigue vivo)
- ultima_actualizacion: DateTimeField (automático)
```

## Lógica del Juego

1. **Creación de Usuario**: Al crear un usuario, se genera automáticamente un estado inicial con vida 100, energía 100 y recursos 50.

2. **Tipos de Acciones**:
   - **Búsqueda**: Aumenta los recursos
   - **Descanso**: Aumenta la energía (máximo 100)
   - **Combate**: Reduce la vida
   - **General**: Reduce la energía

3. **Factor Aleatorio**: Cada acción tiene un resultado variable (impacto base × factor aleatorio 0.5-1.5)

4. **Condición de Muerte**: El jugador muere cuando:
   - La vida llega a 0
   - La energía llega a 0

5. **Progresión**: Cada acción ejecutada incrementa el contador de días sobrevividos

## Panel de Administración

Acceder en: `http://127.0.0.1:8000/admin/`

El panel permite:
- Crear y editar usuarios
- Crear y editar acciones disponibles
- Monitorear el estado de los jugadores
- Ver el historial de cambios

## Mejoras Implementadas

- ✅ Código completamente comentado en tercera persona
- ✅ Estructura modular y fácil de mantener
- ✅ Relaciones correctamente implementadas entre tablas
- ✅ Lógica de juego con componente aleatorio
- ✅ Panel de administración funcional
- ✅ Comando personalizado para cargar datos
- ✅ Validación de entrada en endpoints
- ✅ Respuestas claras y estructuradas

## Autor

Este proyecto fue desarrollado como respuesta al hackathon de Django REST Framework.

## Licencia

Este proyecto se distribuye bajo la licencia MIT.
