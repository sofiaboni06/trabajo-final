# Documentación de Endpoints - Hackathon: Survive the Outbreak API

## Base URL
```
http://127.0.0.1:8000/api/
```

---

## Endpoints de Usuarios

### 1. Listar Todos los Usuarios
**GET** `/usuarios/`

**Descripción**: Se obtiene una lista completa de todos los usuarios registrados en el sistema.

**Respuesta (200 OK)**:
```json
[
    {
        "id": 1,
        "username": "jugador1",
        "password": "contraseña123"
    }
]
```

---

### 2. Crear un Nuevo Usuario
**POST** `/usuarios/`

**Descripción**: Se crea un nuevo usuario en el sistema. Al crear el usuario, se genera automáticamente un estado inicial con vida 100, energía 100 y recursos 50.

**Body**:
```json
{
    "username": "jugador1",
    "password": "contraseña123"
}
```

**Respuesta (201 Created)**:
```json
{
    "id": 1,
    "username": "jugador1",
    "password": "contraseña123"
}
```

---

### 3. Obtener Detalles de un Usuario
**GET** `/usuarios/{id}/`

**Descripción**: Se obtiene la información de un usuario específico mediante su ID.

**Parámetros**:
- `id` (path): Identificador único del usuario

**Respuesta (200 OK)**:
```json
{
    "id": 1,
    "username": "jugador1",
    "password": "contraseña123"
}
```

---

### 4. Consultar Estado de un Usuario (Con Relación)
**GET** `/usuarios/{id}/estado/`

**Descripción**: Se obtiene el estado detallado de un usuario incluyendo su información de juego (vida, energía, recursos, días sobrevividos). Este endpoint aprovecha la relación uno a uno entre Usuario y EstadoJugador.

**Parámetros**:
- `id` (path): Identificador único del usuario

**Respuesta (200 OK)**:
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

---

## Endpoints de Acciones

### 1. Listar Todas las Acciones
**GET** `/acciones/`

**Descripción**: Se obtiene un listado de todas las acciones disponibles que los jugadores pueden ejecutar en el juego.

**Respuesta (200 OK)**:
```json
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
    },
    {
        "id": 4,
        "nombre": "Explorar refugio",
        "descripcion": "El jugador explora un refugio abandonado en busca de suministros",
        "impacto_base": 50,
        "tipo": "busqueda"
    },
    {
        "id": 5,
        "nombre": "Construir barricada",
        "descripcion": "El jugador construye una barricada para protegerse",
        "impacto_base": -15,
        "tipo": "general"
    },
    {
        "id": 6,
        "nombre": "Dormir profundamente",
        "descripcion": "El jugador duerme durante varias horas para recuperarse completamente",
        "impacto_base": 60,
        "tipo": "descanso"
    }
]
```

---

### 2. Obtener Detalles de una Acción
**GET** `/acciones/{id}/`

**Descripción**: Se obtiene la información detallada de una acción específica.

**Parámetros**:
- `id` (path): Identificador único de la acción

**Respuesta (200 OK)**:
```json
{
    "id": 1,
    "nombre": "Buscar comida",
    "descripcion": "El jugador busca alimentos en el área circundante",
    "impacto_base": 30,
    "tipo": "busqueda"
}
```

---

## Endpoints de Estado del Jugador

### 1. Listar Todos los Estados
**GET** `/estados/`

**Descripción**: Se obtiene una lista de todos los estados de jugadores registrados.

**Respuesta (200 OK)**:
```json
[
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
]
```

---

### 2. Obtener Estado del Jugador Autenticado
**GET** `/estados/mi_estado/`

**Descripción**: Se obtiene el estado actual del jugador que realiza la solicitud. Requiere que el usuario esté autenticado.

**Respuesta (200 OK)**:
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

**Respuesta (401 Unauthorized)**:
```json
{
    "error": "Usuario no autenticado"
}
```

---

### 3. Ejecutar una Acción
**POST** `/estados/{id}/ejecutar_accion/`

**Descripción**: Se ejecuta una acción sobre el estado del jugador. Este endpoint es fundamental en el juego ya que:
- Utiliza la relación entre tablas para modificar el estado del jugador
- Aplica un componente aleatorio al impacto (factor 0.5 a 1.5)
- Valida que el jugador esté vivo
- Actualiza vida, energía, recursos y días sobrevividos según el tipo de acción
- Determina si el jugador ha muerto

**Parámetros**:
- `id` (path): Identificador del estado del jugador

**Body**:
```json
{
    "accion_id": 1
}
```

**Respuesta (200 OK)**:
```json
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
```

**Respuesta (400 Bad Request - Jugador muerto)**:
```json
{
    "error": "El jugador está muerto"
}
```

**Respuesta (400 Bad Request - Acción no especificada)**:
```json
{
    "error": "accion_id es requerido"
}
```

**Respuesta (404 Not Found - Acción no existe)**:
```json
{
    "detail": "Not found."
}
```

---

### 4. Obtener Ranking de Jugadores
**GET** `/estados/ranking/`

**Descripción**: Se obtiene un listado de todos los jugadores ordenados por la cantidad de días sobrevividos en orden descendente. Los jugadores que más tiempo han sobrevivido aparecen primero. Este endpoint utiliza la relación entre EstadoJugador y Usuario.

**Respuesta (200 OK)**:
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
        "energia": 85,
        "recursos": 92,
        "dias_sobrevividos": 5,
        "vivo": true
    }
]
```

---

### 5. Obtener Estado Específico
**GET** `/estados/{id}/`

**Descripción**: Se obtiene el estado detallado de un jugador específico mediante el ID del estado.

**Parámetros**:
- `id` (path): Identificador único del estado

**Respuesta (200 OK)**:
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

---

## Códigos de Estado HTTP

| Código | Significado | Cuando Ocurre |
|--------|------------|---------------|
| 200 | OK | La solicitud fue exitosa |
| 201 | Created | Un nuevo recurso fue creado |
| 400 | Bad Request | Datos inválidos o jugador muerto |
| 401 | Unauthorized | Usuario no autenticado |
| 404 | Not Found | Recurso no encontrado |
| 500 | Server Error | Error interno del servidor |

---

## Ejemplo de Flujo Completo

```bash
# 1. Crear usuario
curl -X POST http://127.0.0.1:8000/api/usuarios/ \
  -H "Content-Type: application/json" \
  -d '{"username": "sobreviviente1", "password": "seguro123"}'

# Respuesta: {"id": 1, "username": "sobreviviente1", "password": "seguro123"}

# 2. Ver acciones disponibles
curl http://127.0.0.1:8000/api/acciones/

# 3. Ejecutar primera acción (Buscar comida - ID 1)
curl -X POST http://127.0.0.1:8000/api/estados/1/ejecutar_accion/ \
  -H "Content-Type: application/json" \
  -d '{"accion_id": 1}'

# 4. Ejecutar segunda acción (Descansar - ID 2)
curl -X POST http://127.0.0.1:8000/api/estados/1/ejecutar_accion/ \
  -H "Content-Type: application/json" \
  -d '{"accion_id": 2}'

# 5. Ver estado actual
curl http://127.0.0.1:8000/api/usuarios/1/estado/

# 6. Ver ranking completo
curl http://127.0.0.1:8000/api/estados/ranking/
```

---

## Lógica de Impacto de Acciones

Cada acción tiene un `impacto_base` que se multiplica por un factor aleatorio (0.5 a 1.5):

```
impacto_total = impacto_base × factor_aleatorio

Donde: factor_aleatorio ∈ [0.5, 1.5]
```

Según el tipo de acción:

| Tipo | Efecto |
|------|--------|
| `busqueda` | Aumenta recursos |
| `descanso` | Aumenta energía (máx 100) |
| `combate` | Reduce vida |
| `general` | Reduce energía (-10) |

---

## Validaciones

- **Usuario muerto**: No se pueden ejecutar acciones
- **Acción inválida**: Retorna 404
- **Datos incompletos**: Retorna 400 con descripción del error
- **Valores mínimos**: vida, energía y recursos nunca bajan de 0

---

## Mejoras Implementadas

✅ Todos los endpoints están completamente comentados en tercera persona
✅ Relaciones correctas entre tablas (OneToOne, ForeignKey)
✅ Lógica de juego con componente aleatorio
✅ Validación de estado del jugador
✅ Respuestas estructuradas y claras
✅ Pruebas unitarias incluidas
✅ Panel de administración funcional
